# routes/unsubscribe.py




@unsubscribe_bp.route('/unsubscribe/<token>')
def unsubscribe(token):
    log = UnsubscribeLog(token=token)
    db.session.add(log)
    db.session.commit()
    return render_template("unsubscribed.html")