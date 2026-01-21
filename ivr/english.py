import os
from flask import Blueprint, request, Response, render_template
from dotenv import load_dotenv

load_dotenv()

english_bp = Blueprint("english", __name__)
ASSOCIATE_NUMBER = "917760654301"

@english_bp.route("/ivr/english", methods=["GET"])
def english_menu():
    return render_template("ivr/english.xml")

@english_bp.route("/ivr/english/handle", methods=["POST"])
def english_handle():
    digit = request.form.get("Digits")

    if digit == "1":
        return Response("""
        <Response>
            <Play>https://github.com/Mrinal0304/PLIVO/blob/main/file_example_MP3_1MG.mp3</Play>
        </Response>
        """, mimetype="text/xml")

    if digit == "2":
        return Response(f"""
        <Response>
            <Dial>{ASSOCIATE_NUMBER}</Dial>
        </Response>
        """, mimetype="text/xml")

    return Response("""
    <Response>
        <Speak>Invalid input.</Speak>
        <Redirect>/ivr/english</Redirect>
    </Response>
    """, mimetype="text/xml")
