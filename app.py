import tkinter as tk
from tkinter import scrolledtext, messagebox, ttk
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors

def generate_pdf(content, file_path):
    doc = SimpleDocTemplate(file_path, pagesize=A4)
    styles = getSampleStyleSheet()
    story = []
    for block in content.split("\n\n"):
        story.append(Paragraph(block, styles["Normal"]))
    doc.build(story)
    messagebox.showinfo("Sucesso", f"PDF gerado com sucesso: {file_path}")

def on_generate_contract():
    contratante = entry_contratante.get()
    loja = entry_loja.get()
    contratado = entry_contratado.get()
    valor = entry_valor.get()
    carga = entry_carga.get()
    data = entry_data.get()
    especificacoes = text_especificacoes.get("1.0", tk.END).strip()
    
    content = f"""
<b>CONTRATO DE PRESTAÇÃO DE SERVIÇOS DE CONSULTORIA TÉCNICA – FIVEM</b><br/><br/>

<b>CONTRATANTE:</b> {contratante}<br/>
<b>Loja:</b> {loja}<br/>
<b>CONTRATADO:</b> {contratado}<br/><br/>

As partes acima identificadas resolvem firmar o presente Contrato de Prestação de Serviços de Consultoria Técnica,
que será regido pelas cláusulas e condições a seguir:<br/><br/>

<b>CLÁUSULA 1 – DO OBJETO</b><br/>
O presente contrato tem como objeto a prestação de serviços de consultoria técnica para servidor FiveM, incluindo
exclusivamente manutenção, configuração e suporte técnico de scripts já existentes.<br/><br/>

<b>Especificações do Projeto:</b><br/>
{especificacoes}<br/><br/>

<b>CLÁUSULA 2 – DO ESCOPO DOS SERVIÇOS</b><br/>
Estão inclusos no escopo deste contrato:<br/>
- Manutenção de scripts existentes;<br/>
- Configuração e ajustes técnicos de scripts;<br/>
- Correção de erros e otimizações;<br/>
- Suporte técnico contínuo relacionado aos scripts do servidor.<br/><br/>

<b>CLÁUSULA 3 – DOS SERVIÇOS NÃO INCLUSOS</b><br/>
Não fazem parte do escopo deste contrato:<br/>
- Desenvolvimento de novos sistemas do zero;<br/>
- Criação ou modificação de NUI;<br/>
- Desenvolvimento ou alteração de roupas, veículos ou mapas;<br/>
- Qualquer demanda que extrapole manutenção e configuração de scripts.<br/><br/>

<b>CLÁUSULA 4 – DA CARGA HORÁRIA</b><br/>
A carga horária será de {carga} horas diárias, de segunda a sexta-feira, em horários a serem alinhados entre as partes.<br/><br/>

<b>CLÁUSULA 5 – DO VALOR E PAGAMENTO</b><br/>
Pelos serviços prestados, o CONTRATANTE pagará ao CONTRATADO o valor mensal de R$ {valor},
com vencimento a ser acordado entre as partes.<br/><br/>

<b>CLÁUSULA 6 – DAS DEMANDAS EXTRAORDINÁRIAS</b><br/>
Demandas que não estejam previstas neste contrato poderão ser negociadas separadamente, mediante novo acordo
entre as partes.<br/><br/>

<b>CLÁUSULA 7 – DO FORO</b><br/>
Fica eleito o foro da comarca do CONTRATANTE para dirimir quaisquer dúvidas oriundas deste contrato, renunciando
as partes a qualquer outro, por mais privilegiado que seja.<br/><br/>

E por estarem assim justas e acordadas, firmam o presente contrato.<br/><br/><br/>


<b>Loja: </b><b>{loja}</b><br/>
<b>CONTRATANTE:</b>
<br/> {contratante}<br/>

___________________________________________<br/>
CONTRATADO<br/><br/>

Data: {data}
"""
    
    file_path = "Contrato_Consultoria_FiveM_v2.pdf"
    generate_pdf(content, file_path)

def generate_resume_pdf(name, email, phone, address, summary, experience, education, skills, template, file_path):
    doc = SimpleDocTemplate(file_path, pagesize=A4)
    styles = getSampleStyleSheet()
    story = []
    
    if template == "Moderno":
        # Modern template
        title_style = ParagraphStyle('Title', parent=styles['Heading1'], fontSize=18, spaceAfter=20, alignment=1)
        section_style = ParagraphStyle('Section', parent=styles['Heading2'], fontSize=14, spaceAfter=10)
        normal_style = styles['Normal']
        
        story.append(Paragraph(name, title_style))
        story.append(Paragraph(f"Email: {email} | Telefone: {phone}", normal_style))
        story.append(Paragraph(f"Endereço: {address}", normal_style))
        story.append(Spacer(1, 12))
        
        story.append(Paragraph("Resumo Profissional", section_style))
        story.append(Paragraph(summary, normal_style))
        story.append(Spacer(1, 12))
        
        story.append(Paragraph("Experiência Profissional", section_style))
        story.append(Paragraph(experience.replace('\n', '<br/>'), normal_style))
        story.append(Spacer(1, 12))
        
        story.append(Paragraph("Educação", section_style))
        story.append(Paragraph(education.replace('\n', '<br/>'), normal_style))
        story.append(Spacer(1, 12))
        
        story.append(Paragraph("Habilidades", section_style))
        story.append(Paragraph(skills.replace('\n', '<br/>'), normal_style))
        
    elif template == "Clássico":
        # Classic template
        title_style = ParagraphStyle('Title', parent=styles['Heading1'], fontSize=20, spaceAfter=20, alignment=0)
        section_style = ParagraphStyle('Section', parent=styles['Heading2'], fontSize=14, spaceAfter=10, underline=True)
        
        story.append(Paragraph(name, title_style))
        story.append(Paragraph(f"Email: {email}", styles['Normal']))
        story.append(Paragraph(f"Telefone: {phone}", styles['Normal']))
        story.append(Paragraph(f"Endereço: {address}", styles['Normal']))
        story.append(Spacer(1, 12))
        
        story.append(Paragraph("Resumo Profissional", section_style))
        story.append(Paragraph(summary, styles['Normal']))
        story.append(Spacer(1, 12))
        
        story.append(Paragraph("Experiência Profissional", section_style))
        story.append(Paragraph(experience.replace('\n', '<br/>'), styles['Normal']))
        story.append(Spacer(1, 12))
        
        story.append(Paragraph("Educação", section_style))
        story.append(Paragraph(education.replace('\n', '<br/>'), styles['Normal']))
        story.append(Spacer(1, 12))
        
        story.append(Paragraph("Habilidades", section_style))
        story.append(Paragraph(skills.replace('\n', '<br/>'), styles['Normal']))
        
    elif template == "Minimalista":
        # Minimalist template
        title_style = ParagraphStyle('Title', parent=styles['Heading1'], fontSize=16, spaceAfter=10, alignment=0)
        section_style = ParagraphStyle('Section', parent=styles['Heading2'], fontSize=12, spaceAfter=5, textColor=colors.gray)
        
        story.append(Paragraph(name, title_style))
        story.append(Paragraph(f"{email} | {phone} | {address}", styles['Normal']))
        story.append(Spacer(1, 12))
        
        story.append(Paragraph("Resumo", section_style))
        story.append(Paragraph(summary, styles['Normal']))
        story.append(Spacer(1, 12))
        
        story.append(Paragraph("Experiência", section_style))
        story.append(Paragraph(experience.replace('\n', '<br/>'), styles['Normal']))
        story.append(Spacer(1, 12))
        
        story.append(Paragraph("Educação", section_style))
        story.append(Paragraph(education.replace('\n', '<br/>'), styles['Normal']))
        story.append(Spacer(1, 12))
        
        story.append(Paragraph("Habilidades", section_style))
        story.append(Paragraph(skills.replace('\n', '<br/>'), styles['Normal']))
    
    doc.build(story)
    messagebox.showinfo("Sucesso", f"Currículo PDF gerado com sucesso: {file_path}")

def on_generate_resume():
    name = entry_name.get()
    email = entry_email.get()
    phone = entry_phone.get()
    address = entry_address.get()
    summary = text_summary.get("1.0", tk.END).strip()
    experience = text_experience.get("1.0", tk.END).strip()
    education = text_education.get("1.0", tk.END).strip()
    skills = text_skills.get("1.0", tk.END).strip()
    template = template_var.get()
    
    file_path = f"Curriculo_{name.replace(' ', '_')}.pdf"
    generate_resume_pdf(name, email, phone, address, summary, experience, education, skills, template, file_path)

# Criar a janela principal
root = tk.Tk()
root.title("Gerador de PDF - Contrato e Currículo")

notebook = ttk.Notebook(root)
notebook.pack(expand=True, fill='both')

# Aba Contrato
frame_contract = ttk.Frame(notebook)
notebook.add(frame_contract, text='Contrato')

# Campos de entrada para contrato
tk.Label(frame_contract, text="Nome do Contratante:").grid(row=0, column=0, sticky="e", padx=5, pady=5)
entry_contratante = tk.Entry(frame_contract, width=50)
entry_contratante.grid(row=0, column=1, padx=5, pady=5)
entry_contratante.insert(0, "___________________________________________")

tk.Label(frame_contract, text="Loja:").grid(row=1, column=0, sticky="e", padx=5, pady=5)
entry_loja = tk.Entry(frame_contract, width=50)
entry_loja.grid(row=1, column=1, padx=5, pady=5)
entry_loja.insert(0, "___________________________________________")

tk.Label(frame_contract, text="Nome do Contratado:").grid(row=2, column=0, sticky="e", padx=5, pady=5)
entry_contratado = tk.Entry(frame_contract, width=50)
entry_contratado.grid(row=2, column=1, padx=5, pady=5)
entry_contratado.insert(0, "___________________________________________")

tk.Label(frame_contract, text="Valor Mensal (R$):").grid(row=3, column=0, sticky="e", padx=5, pady=5)
entry_valor = tk.Entry(frame_contract, width=50)
entry_valor.grid(row=3, column=1, padx=5, pady=5)
entry_valor.insert(0, "0,0")

tk.Label(frame_contract, text="Carga Horária (horas diárias):").grid(row=4, column=0, sticky="e", padx=5, pady=5)
entry_carga = tk.Entry(frame_contract, width=50)
entry_carga.grid(row=4, column=1, padx=5, pady=5)
entry_carga.insert(0, "5 (cinco)")

tk.Label(frame_contract, text="Data:").grid(row=5, column=0, sticky="e", padx=5, pady=5)
entry_data = tk.Entry(frame_contract, width=50)
entry_data.grid(row=5, column=1, padx=5, pady=5)
entry_data.insert(0, "____/____/________")

# Área de texto para especificações do projeto
tk.Label(frame_contract, text="Especificações do Projeto:").grid(row=6, column=0, sticky="ne", padx=5, pady=5)
text_especificacoes = scrolledtext.ScrolledText(frame_contract, wrap=tk.WORD, width=50, height=10)
text_especificacoes.grid(row=6, column=1, padx=5, pady=5)
text_especificacoes.insert(tk.END, """- Servidor FiveM com scripts personalizados para roleplay;\n- Manutenção preventiva semanal;\n- Suporte 24/7 para emergências;\n- Otimização de performance para até 100 jogadores.""")

# Botão para gerar PDF contrato
generate_contract_button = tk.Button(frame_contract, text="Gerar PDF Contrato", command=on_generate_contract)
generate_contract_button.grid(row=7, column=0, columnspan=2, pady=20)

# Aba Currículo
frame_resume = ttk.Frame(notebook)
notebook.add(frame_resume, text='Currículo')

# Campos de entrada para currículo
tk.Label(frame_resume, text="Nome Completo:").grid(row=0, column=0, sticky="e", padx=5, pady=5)
entry_name = tk.Entry(frame_resume, width=50)
entry_name.grid(row=0, column=1, padx=5, pady=5)

tk.Label(frame_resume, text="Email:").grid(row=1, column=0, sticky="e", padx=5, pady=5)
entry_email = tk.Entry(frame_resume, width=50)
entry_email.grid(row=1, column=1, padx=5, pady=5)

tk.Label(frame_resume, text="Telefone:").grid(row=2, column=0, sticky="e", padx=5, pady=5)
entry_phone = tk.Entry(frame_resume, width=50)
entry_phone.grid(row=2, column=1, padx=5, pady=5)

tk.Label(frame_resume, text="Endereço:").grid(row=3, column=0, sticky="e", padx=5, pady=5)
entry_address = tk.Entry(frame_resume, width=50)
entry_address.grid(row=3, column=1, padx=5, pady=5)

# Área de texto para resumo
tk.Label(frame_resume, text="Resumo Profissional:").grid(row=4, column=0, sticky="ne", padx=5, pady=5)
text_summary = scrolledtext.ScrolledText(frame_resume, wrap=tk.WORD, width=50, height=5)
text_summary.grid(row=4, column=1, padx=5, pady=5)
text_summary.insert(tk.END, "Profissional experiente em desenvolvimento de software com foco em soluções inovadoras e eficientes.")

# Área de texto para experiência
tk.Label(frame_resume, text="Experiência Profissional:").grid(row=5, column=0, sticky="ne", padx=5, pady=5)
text_experience = scrolledtext.ScrolledText(frame_resume, wrap=tk.WORD, width=50, height=10)
text_experience.grid(row=5, column=1, padx=5, pady=5)
text_experience.insert(tk.END, """- Desenvolvedor Sênior (2020 - Presente)\n  Empresa XYZ\n  - Desenvolvimento de aplicações web usando Python e Django\n  - Liderança de equipe de 5 desenvolvedores\n\n- Desenvolvedor Junior (2018 - 2020)\n  Empresa ABC\n  - Manutenção de sistemas legados\n  - Implementação de novas funcionalidades""")

# Área de texto para educação
tk.Label(frame_resume, text="Educação:").grid(row=6, column=0, sticky="ne", padx=5, pady=5)
text_education = scrolledtext.ScrolledText(frame_resume, wrap=tk.WORD, width=50, height=5)
text_education.grid(row=6, column=1, padx=5, pady=5)
text_education.insert(tk.END, """- Bacharelado em Ciência da Computação\n  Universidade XYZ (2014 - 2018)\n\n- Curso de Especialização em Desenvolvimento Web\n  Instituto ABC (2019)""")

# Área de texto para habilidades
tk.Label(frame_resume, text="Habilidades:").grid(row=7, column=0, sticky="ne", padx=5, pady=5)
text_skills = scrolledtext.ScrolledText(frame_resume, wrap=tk.WORD, width=50, height=5)
text_skills.grid(row=7, column=1, padx=5, pady=5)
text_skills.insert(tk.END, """- Linguagens: Python, JavaScript, Java\n- Frameworks: Django, React, Spring\n- Banco de Dados: PostgreSQL, MongoDB\n- Ferramentas: Git, Docker, AWS""")

# Seleção de modelo
tk.Label(frame_resume, text="Modelo:").grid(row=8, column=0, sticky="e", padx=5, pady=5)
template_var = tk.StringVar(value="Moderno")
template_menu = ttk.Combobox(frame_resume, textvariable=template_var, values=["Moderno", "Clássico", "Minimalista"])
template_menu.grid(row=8, column=1, padx=5, pady=5)

# Botão para gerar PDF currículo
generate_resume_button = tk.Button(frame_resume, text="Gerar PDF Currículo", command=on_generate_resume)
generate_resume_button.grid(row=9, column=0, columnspan=2, pady=20)

# Iniciar o loop da aplicação
root.mainloop()