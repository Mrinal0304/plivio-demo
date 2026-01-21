from flask import Blueprint, request, Response, render_template

language_bp = Blueprint("language", __name__)

@language_bp.route("/ivr/language", methods=["GET"])
def language_menu():
    return render_template("ivr/language.xml")

@language_bp.route("/ivr/language/handle", methods=["POST"])
def language_handle():
    digit = request.form.get("Digits")

    if digit == "1":
        redirect = "/ivr/english"
    elif digit == "2":
        redirect = "/ivr/spanish"
    else:
        redirect = "/ivr/language"

    return Response(f"""
    <Response>
        <Redirect>{redirect}</Redirect>
    </Response>
    """, mimetype="text/xml")
