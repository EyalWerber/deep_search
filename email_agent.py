import os
from typing import Dict

import sendgrid
from sendgrid.helpers.mail import Email, Mail, Content, To
from agents import Agent, function_tool, ModelSettings


@function_tool
def send_email(subject: str, html_body: str) -> dict:
    """Send an email with the given subject and HTML body"""
    sg = sendgrid.SendGridAPIClient(api_key=os.getenv("SENDGRID_API_KEY"))
    from_email = Email(os.getenv("SENDER"))
    to_email = To(os.getenv("RECIEVER"))
    content = Content("text/html", html_body)
    mail = Mail(from_email, to_email, subject, content).get()
    response = sg.client.mail.send.post(request_body=mail)
    print("Email response", response.status_code)
    if response.status_code not in (200, 202):
        raise Exception(f"SendGrid error {response.status_code}: {response.body}")
    return {"status": "success"}


INSTRUCTIONS = """You are able to send a nicely formatted HTML email based on a detailed report.
You will be provided with a detailed report. You should use your tool to send one Email, providing the
report converted into clean, well presented HTML with an appropriate subject line"""

email_agent = Agent(
    name = "Email agent",
    instructions = INSTRUCTIONS,
    tools = [send_email],
    model = "gpt-4o-mini",
    model_settings=ModelSettings(tool_choice="required")
)
