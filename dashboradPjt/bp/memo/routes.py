from flask import Blueprint, render_template, request, redirect, session
from utils.json_manager import load_memos, save_memos
from datetime import datetime
import uuid

memo_bp = Blueprint(
    'memo',
    __name__,
    url_prefix='/memo'
)

# memo_write_form
@memo_bp.route('/write_form', methods=['GET'])
def write_form():
    return render_template('memo/write_form.html')

# memo_write_confirm
@memo_bp.route('/write_confirm', methods=['POST'])
def write_confirm():
    title = request.form['title']
    memocontent = request.form['memocontent']

    mId = session.get('signedId')

    # 로그인 전 테스트용
    if mId == None:
        mId = 'test'

    memos = load_memos()

    if mId not in memos:
        memos[mId] = []

    now = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

    memo = {
        'memoId': str(uuid.uuid4()),
        'title': title,
        'content': memocontent,
        'regDate': now,
        'updateDate': now
    }

    memos[mId].append(memo)

    save_memos(memos)

    return render_template('memo/write_result.html')

# memo_list_form
@memo_bp.route('/list_form', methods=['GET'])
def list_form():
    
    mId = session.get('signedId')

    # 로그인 전 테스트용
    if mId == None:
        mId = 'test'

    memos = load_memos()
    userMemos = memos.get(mId, [])

    sort = request.args.get('sort')

    if sort == 'oldest':
        userMemos.sort(key=lambda x: x['regDate'])
    else:
        userMemos.sort(
            key=lambda x: x['regDate'],
            reverse=True
        )

    return render_template(
        'memo/list_form.html',
        memos = userMemos
    )

# memo_modify_form
@memo_bp.route('/modify_form/<memoId>', methods=['GET'])
def modify_form(memoId):

    mId = session.get('signedId')

    if mId == None:
        mId = 'test'

    memos = load_memos()
    userMemos = memos.get(mId, [])
    
    for memo in userMemos:
        if memo['memoId'] == memoId:
            return render_template(
                'memo/modify_form.html',
                memo = memo
            )

    return redirect('/memo/list_form')

# memo_modify_confirm
@memo_bp.route('/modify_confirm', methods=['POST'])
def modify_confirm():

    mId = session.get('signedId')

    if mId == None:
        mId = 'test'

    memos = load_memos()
    userMemos = memos.get(mId, [])

    memoId = request.form['memoId']
    title = request.form['title']
    memocontent = request.form['memocontent']

    now = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

    for memo in userMemos:
        if memo['memoId'] == memoId:
            memo['title'] = title
            memo['content'] = memocontent
            memo['updateDate'] = now

    save_memos(memos)

    return redirect('/memo/list_form')

# memo_delete_confirm
@memo_bp.route('/delete_confirm/<memoId>', methods=['GET'])
def delete_confirm(memoId):

    mId = session.get('signedId')

    if mId == None:
        mId = 'test'

    memos = load_memos()
    userMemos = memos.get(mId, [])

    for memo in userMemos:
        if memo['memoId'] == memoId:
            userMemos.remove(memo)
            break

    save_memos(memos)

    return redirect('/memo/list_form')