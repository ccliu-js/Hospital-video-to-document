from weasyprint import HTML

def generate_medical_pdf(dynamic_content: str, output_url: str):
    """
    根据传入的动态内容生成单页病例 PDF，并保存到指定路径。

    :param dynamic_content: 查房记录下方要显示的动态内容字符串
    :param output_url: PDF 文件保存路径，例如 "/data/medical_form.pdf"
    """
    html_template = f"""
    <!DOCTYPE html>
    <html>
    <head>
    <meta charset="utf-8">
    <style>
    @page {{ size: A4; margin: 10mm; }}

    body {{
        font-family: SimSun, serif;
        font-size: 12pt;
        line-height: 1.4;
    }}

    h1 {{
        text-align: center;
        font-size: 18pt;
        margin-bottom: 2mm;
        page-break-after: avoid;
    }}

    .container {{
        border: 2px solid #000;
        padding: 10px;
        box-sizing: border-box;
        height: 237mm;
        overflow: hidden;
        page-break-inside: avoid;
        position: relative;
    }}

    h2 {{
        font-size: 14pt;
        margin-top: 15px;
        margin-bottom: 5px;
        border-bottom: 1px solid #444;
        padding-bottom: 2px;
        page-break-inside: avoid;
    }}

    table {{
        width: 100%;
        border-collapse: collapse;
        margin-bottom: 10px;
    }}
    table, th, td {{
        border: 1px solid #444;
    }}
    th, td {{
        padding: 6px;
        font-size: 12pt;
        vertical-align: middle;
    }}
    th {{
        background-color: #f0f0f0;
    }}

    .signature {{
        position: absolute;
        bottom: 10px;
        left: 10px;
        right: 10px;
        display: flex;
        align-items: center;
        font-size: 12pt;
        gap: 10px;
    }}
    .signature-line {{
        border-bottom: 1px dashed #000;
        flex-grow: 1;
        height: 1px;
        margin-right: 10px;
    }}

    #dynamic_content {{
        margin-top: 10px;
        font-size: 12pt;
        line-height: 1.4;
    }}
    </style>
    </head>
    <body>

    <h1>病历表单模板</h1>

    <div class="container">
        <h2>基本信息</h2>
        <table>
            <tr><th>姓名</th><td>Trump</td><th>性别</th><td>男</td></tr>
            <tr><th>年龄</th><td>45</td><th>住院号</th><td>612345</td></tr>
            <tr><th>床号</th><td>12A</td><th>入院时间</th><td>2026-05-01</td></tr>
            <tr><th>科目</th><td>妇产科</td><th>主治医生</th><td>李医生</td></tr>
        </table>

        <h2>病史记录</h2>
        <p>
            患者于一周前出现上腹疼痛伴恶心，否认呕血、黑便，既往无胃病史。疼痛性质为隐痛，偶尔阵发性加重，进食后略缓解。伴有轻度食欲下降，
            无明显体重下降。既往无慢性胃病史，无手术史，家族中无胃肠疾病史。近期无服用非甾体抗炎药及其他药物史。无明显发热、黄疸或心悸。
        </p>

        <h2>查房记录</h2>
        <table>
            <tr><th>体温</th><td>36.8℃</td><th>血压</th><td>130/80</td></tr>
            <tr><th>心率</th><td>80</td><th>呼吸频率</th><td>45</td></tr>
        </table>

        <!-- 动态内容 -->
        <div id="dynamic_content">
            {dynamic_content}
        </div>

        <!-- 签名固定底部 -->
        <div class="signature">
            <span>主治医生签名</span>
            <span class="signature-line"></span>
            <span>护士签名</span>
            <span class="signature-line"></span>
        </div>
    </div>

    </body>
    </html>
    """

    HTML(string=html_template).write_pdf(output_url)
    print(f"PDF生成完成：{output_url}")


if __name__ == "__main__":
    dynamic_content = "患者主诉：上腹疼痛伴恶心，持续一周。体温36.8℃，血压130/80 mmHg，心率80 bpm，呼吸频率45 bpm。"
    output_url = "output/medical_form.pdf"
    generate_medical_pdf(dynamic_content, output_url)