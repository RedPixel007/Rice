from flask import render_template, Blueprint, request,session
from database.sql_provider import SQLProvider
from os import path
from query_bp.model_route import model_route
from config import REPORT_CONFIG
from access import login_required, group_required

blueprint_report = Blueprint('report_bp', __name__, template_folder='templates')
provider = SQLProvider(path.join(path.dirname(__file__), 'sql'))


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
        request.form.get('report_id', 'traffic')
    )
    pass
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