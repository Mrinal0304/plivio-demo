import os
from flask import Blueprint, request, Response, render_template
from dotenv import load_dotenv

load_dotenv()

spanish_bp = Blueprint("spanish", __name__)
ASSOCIATE_NUMBER = "917760654301"

@spanish_bp.route("/ivr/spanish", methods=["GET"])
def spanish_menu():
    return render_template("ivr/spanish.xml")

@spanish_bp.route("/ivr/spanish/handle", methods=["POST"])
def spanish_handle():
    digit = request.form.get("Digits")

    if digit == "1":
        return Response("""
        <Response>
            <Play>https://github.com/Mrinal0304/PLIVO/blob/main/file_example_MP3_700KB.mp3</Play>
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
        <Speak language="es-ES">Entrada inválida.</Speak>
        <Redirect>/ivr/spanish</Redirect>
    </Response>
    """, mimetype="text/xml")
