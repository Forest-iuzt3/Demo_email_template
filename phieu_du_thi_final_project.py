import os
import smtplib
from dotenv import load_dotenv

from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import json
from jinja2 import Template

load_dotenv()
template = '''
<html lang="vi">
<head>
<meta charset="UTF-8">
<title>Giấy báo dự thi</title>
</head>

<body style="margin:0;padding:0;background:#f1f5ff;">
<table width="100%" cellpadding="0" cellspacing="0">
<tr>
<td align="center" style="padding:30px 0;">

<table width="620" cellpadding="0" cellspacing="0"
style="background:#ffffff;
font-family:Segoe UI,Arial,sans-serif;
font-size:13.5px;
line-height:1.5;
color:#212529;
border-radius:10px;
box-shadow:0 8px 24px rgba(0,0,0,0.08);
overflow:hidden;">

<!-- HEADER -->
<tr>
<td style="background:linear-gradient(135deg,#1c7ed6,#4dabf7);
padding:22px;text-align:center;color:#fff;">
    <div style="font-size:20px;font-weight:700;letter-spacing:0.5px;">
        GIẤY BÁO DỰ THI
    </div>
    <div style="font-size:13.5px;margin-top:6px;">
        KỲ THI ĐÁNH GIÁ NĂNG LỰC ĐHQG-HCM
    </div>
</td>
</tr>

<!-- THÔNG TIN DỰ THI -->
<tr>
<td style="padding:18px 26px 6px 26px;">
    <div style="font-weight:700;color:#1864ab;font-size:14px;">
        📘 THÔNG TIN DỰ THI
    </div>
</td>
</tr>

<tr>
<td style="padding:0 26px 10px 26px;">
<table width="100%" cellpadding="6" cellspacing="0"
style="background:#f8f9ff;border-radius:8px;">
<tr><td width="170">Số báo danh:</td><td><b style="color:#fab005;">{{so_bao_danh}}</b></td></tr>
<tr><td>Ngày giờ thi:</td><td><b>{{ngay_gio_thi}}</b></td></tr>
<tr><td>Địa điểm thi:</td><td><b>{{dia_diem_thi}}</b></td></tr>
<tr><td>Phòng thi:</td><td><b>{{phong_thi}}</b></td></tr>
<tr><td>Mã hồ sơ:</td><td><b>{{ma_ho_so}}</b></td></tr>
<tr><td>Email</td><td><b>{{email}}</b></td></tr>
</table>
</td>
</tr>

<!-- THÔNG TIN CÁ NHÂN -->
<tr>
<td style="padding:16px 26px 6px 26px;">
    <div style="font-weight:700;color:#1864ab;font-size:14px;">
        👤 THÔNG TIN CÁ NHÂN
    </div>
</td>
</tr>

<tr>
<td style="padding:0 26px 10px 26px;">
<table width="100%" cellpadding="6" cellspacing="0"
style="background:#f8f9ff;border-radius:8px;">
<tr><td width="170">Họ và tên:</td><td><b>{{ho_ten}}</b></td></tr>
<tr><td>Ngày sinh:</td><td><b>{{ngay_sinh}}</b></td></tr>
<tr><td>Nơi sinh:</td><td><b>{{noi_sinh}}</b></td></tr>
<tr><td>Email:</td><td><b>{{email}}</b></td></tr>
</table>
</td>
</tr>

<!-- NOTE -->
<tr>
<td style="padding:18px 26px;font-size:12.5px;color:#e8590c;">
    ⚠️ <b>Lưu ý:</b><br>
    – Có mặt đúng giờ quy định.<br>
    – Mang theo giấy tờ tùy thân hợp lệ.
</td>
</tr>

</table>

</td>
</tr>
</table>
</body>
</html>


'''
# os.makedirs("emails_template/html_template", exist_ok=True)
# with open('emails_template/html_template/du_thi.html', 'w', encoding='utf-8') as f:
#     f.write(template)  
#     print('Đã lưu dưới dạng html')

# os.makedirs("plain_text/html_template", exist_ok=True)
# with open('plain_text/html_template/du_thi.html', 'w', encoding='utf-8') as f:
#     f.write(template)  
#     print('Đã lưu dưới dạng html')

# Đọc dữ liệu từ file JSON
with open('du_thi.json', 'r', encoding='utf-8') as f:
    students = json.load(f)

# Đọc template HTML
with open('emails_template/html_template/du_thi.html', 'r', encoding='utf-8') as f:
    template_str = f.read()

template = Template(template_str)

SENDER_EMAIL = os.getenv("email_user")
APP_PASSWORD = os.getenv("password")  
RECEIVER_EMAIL = os.getenv("email_receiver")

TEMPLATE_PATH = "emails_template/html_template/du_thi.html"

with open("du_thi.json", "r", encoding="utf-8") as f:
    data = json.load(f)

with open(TEMPLATE_PATH, "r", encoding="utf-8") as f:
    html = f.read()

msg = MIMEMultipart("alternative")
msg["Subject"] = "Giấy đi thi"
msg["From"] = SENDER_EMAIL
msg["To"] = RECEIVER_EMAIL

msg.attach(MIMEText(html, "html"))

with smtplib.SMTP("smtp.gmail.com", 587) as server:
    server.starttls()
    server.login(SENDER_EMAIL, APP_PASSWORD)
    server.send_message(msg)
    for stu in students:
        html_rendered = template.render(stu)   

        msg = MIMEMultipart("alternative")
        msg["Subject"] = "Giấy báo dự thi ĐGNL ĐHQG-HCM"
        msg["From"] = SENDER_EMAIL
        msg["To"] = stu["email"]

    msg.attach(MIMEText(html_rendered, "html"))  
    server.send_message(msg)


print("Đã gửi xong toàn bộ email!")
