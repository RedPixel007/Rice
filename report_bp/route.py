from urllib import response

from flask import render_template, Blueprint, request,session
from database.sql_provider import SQLProvider
from os import path
from report_bp.model_route import model_route, model_route_ins
from config import REPORT_CONFIG,REPORT_RESULT
from access import login_required, group_required

blueprint_report = Blueprint('report_bp', __name__, template_folder='templates')
provider = SQLProvider(path.join(path.dirname(__file__), 'sql'))

print(path.dirname(__file__))


@blueprint_report.route('/')
@login_required
@group_required
def report_main():
    return render_template('report_main.html',user_name = session["user_group"], reports = REPORT_CONFIG)

@blueprint_report.route('/page')
@login_required
@group_required
def report_page():
    report_id = request.args.get(
        'report_id',
        request.form.get('report_id')
    )


    response = model_route(provider, {"sql":'report_info.sql'}, {"type":report_id})

    response = [list(item.values()) for item in response.result]

    session['reports'][report_id] = response

    session.permanent = True

    print(session['reports'][report_id])

    cur_session = session['reports'][report_id]

    return render_template('report_page.html',user_name = session['user_group'],report_id = report_id,report = REPORT_CONFIG[report_id], session = cur_session)

@blueprint_report.route('/create', methods=['GET', 'POST'])
@login_required
@group_required
def report_create():
    report_id = request.args.get(
        'report_id',
        request.form.get('report_id')
    )
    print("Тута",report_id)
    if request.method == 'GET':
        session['reports'] = session.get('reports',{})
        print(report_id)
        return render_template('report_create.html', user_name = session['user_group'], report_id = report_id,report = REPORT_CONFIG[report_id])


    else:
        params = request.form.getlist("parameters")
        print(params)
        session['reports'] = session.get('reports', {})


        result = any(
            str(arr[1]) == params[0] and str(arr[2]) == params[1]
            for arr in session['reports'][report_id]
        )

        if result:
            return("Отчёт за этот период уже был создан")
        else:
            sql = REPORT_CONFIG[report_id]["call_sql"]

            response = model_route_ins(provider, {"sql_insert":sql}, [params[1],params[0]])

            print(response)

            return render_template('report_create.html', user_name=session['user_group'], report_id=report_id,
                                   report=REPORT_CONFIG[report_id])

@blueprint_report.route('/view')
@login_required
@group_required
def report_view():
    report_id = request.args.get(
        'report_id',
        request.form.get('report_id')
    )
    rh_id = request.args.get(
        'rh_id',
        request.form.get('rh_id')
    )

    response = model_route(provider,REPORT_CONFIG[report_id] , {"rh_id":rh_id})
    print("response",response)
    if response.result == None:
        response.result = []
    return render_template("report_dynamic.html", report_id = report_id,html_title="Отчёт", answer=response.result, column = REPORT_RESULT[report_id], user_name = session['user_group'])
"""
@blueprint_report.route('/execute', methods=['GET'])
@login_required
@group_required
def query_handler():
    query_id = request.args.get(
        'query_id',
        request.form.get('query_id', 'client')
    )
    query_info = QUERY_CONFIG[query_id]

    query_form = QUERY_FORM[query_id]
    query_field = query_form.get("query_field")

    return render_template('query.html', query_name=query_info.get('title'), query=query_field, user_name = session['user_group'])

@blueprint_report.route('/execute', methods=['POST'])
@login_required
@group_required
def query_executor():
    query_id = request.args.get(
        'query_id',
        request.form.get('query_id', 'client')
    )

    query_info = QUERY_CONFIG[query_id]
    title = query_info.get("title")
    query_col = QUERY_RESULT[query_id]
    column_name = query_col.get("column")

    params = dict(request.form)
    print(params)
    response = model_route(provider, query_info, params)

    if response.status:
        return render_template("dynamic.html", html_title=title , answer=response.result, column = column_name, user_name = session['user_group'])
    else:
        return f'Что-то пошло не так, {response.err_message}'
"""