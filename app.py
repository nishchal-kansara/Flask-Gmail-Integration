from flask import Flask, render_template, request
from flask_cors import CORS
from flask_mail import Mail, Message
import os
from dotenv import load_dotenv
import html

load_dotenv()

app = Flask(__name__)
CORS(app)

# Mail configuration
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USERNAME'] = os.getenv('DEL_EMAIL')
app.config['MAIL_PASSWORD'] = os.getenv('PASSWORD')
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USE_SSL'] = False

mail = Mail(app)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/submit", methods=["POST"])
def submit():
    if request.method == "POST":
        name = html.escape(request.form["name"])
        emailID = html.escape(request.form["emailID"])
        message = html.escape(request.form["message"])
        received_site = html.escape(request.form["received_site"])

        subject = f"Contact Form: {received_site}"

        try:
            if received_site == "Site Name 1":
                recipients = [os.getenv('REC_EMAIL_1'), os.getenv('REC_EMAIL_2'), os.getenv('REC_EMAIL_3')]
            elif received_site == "Site Name 2":
                recipients = [os.getenv('REC_EMAIL_1')]
                
            msg = Message(subject, sender=os.getenv('DEL_EMAIL'), recipients=recipients)

            msg.html = f"""
            <html>
            <body style="margin: 0; padding: 0; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; background-color: #f4f4f4;">
                <table width="100%" bgcolor="#f4f4f4" cellpadding="0" cellspacing="0" border="0">
                <tr>
                    <td style="padding: 40px 0;">
                    <table align="center" width="600" cellpadding="0" cellspacing="0" border="0" style="background: #ffffff; border-radius: 12px; box-shadow: 0 0 10px rgba(0,0,0,0.08); padding: 30px;">
                        <tr>
                        <td align="center" style="padding-bottom: 20px;">
                            <h2 style="margin: 0; color: #333333; font-size: 24px;">Contact Form</h2>
                        </td>
                        </tr>
                        <tr>
                        <td>
                            <table width="100%" cellpadding="0" cellspacing="0" border="0">
                            <tr>
                                <td style="padding: 12px; background-color: #f9f9f9; font-weight: 600; color: #555;">Name</td>
                                <td style="padding: 12px;">{name}</td>
                            </tr>
                            <tr>
                                <td style="padding: 12px; background-color: #f9f9f9; font-weight: 600; color: #555;">Email ID</td>
                                <td style="padding: 12px;">{emailID}</td>
                            </tr>
                            <tr>
                                <td style="padding: 12px; background-color: #f9f9f9; font-weight: 600; color: #555;">Message</td>
                                <td style="padding: 12px; white-space: pre-wrap; color: #333;">{message}</td>
                            </tr>
                            </table>
                        </td>
                        </tr>
                        <tr>
                        <td align="center" style="padding-top: 30px; font-size: 12px; color: #aaa;">
                            This email was sent from {received_site} contact form.
                        </td>
                        </tr>
                    </table>
                    </td>
                </tr>
                </table>
            </body>
            </html>
            """
            
            mail.send(msg)
            return {"status": "success"}, 200

        except Exception as e:
            return {"status": "error"}, 500

if __name__ == '__main__':
    app.run(host="0.0.0.0", debug=True)
