from flask import Flask, render_template,request,send_file
from pypdf import PdfWriter,PdfReader
import os
app=Flask(__name__)
UPLOAD_FOLDER='uploads'
OUTPUT_FOLDER='outputs'
app.config['UPLOAD_FOLDER']=UPLOAD_FOLDER
app.config['OUTPUT_FOLDER']=OUTPUT_FOLDER
@app.route('/')
def home():
	return render_template('index.html')
@app.route('/merge',methods=['POST'])
def merge_pdfs():
	files=request.files.getlist('pdf_file')


	if len(files)<2:
		return "please upload at least 2 pdf files"
	merger=PdfWriter()
	for file in files:
		save_path=os.path.join(app.config['UPLOAD_FOLDER'],file.filename)
		file.save(save_path)
		merger.append(save_path)
	output_path=os.path.join(app.config['OUTPUT_FOLDER'],'merged.pdf')
	merger.write(output_path)
	merger.close()
	return send_file(output_path,as_attachment=True)


@app.route('/split',methods=['POST'])
def split_pdf():
	file=request.files['split_pdf']
	if file.filename=='':
		return "no file is selected"
	save_path=os.path.join(app.config['UPLOAD_FOLDER'],file.filename)
	file.save(save_path)
	reader=PdfReader(save_path)
	for page_num in range(len(reader.pages)):
		writer=PdfWriter()
		writer.add_page(reader.pages[page_num])
		output_filename=f'page_{page_num+1}.pdf'
		output_path=os.path.join(app.config['OUTPUT_FOLDER'],output_filename)
		with open(output_path,'wb') as output_file:
			writer.write(output_file)
	return "PDF split successfully"

@app.route('/extract_text',methods=['POST'])
def extract_text():
	file=request.files['text_pdf']
	if file.filename=='':
		return "no file is selected"
	save_path=os.path.join(app.config['UPLOAD_FOLDER'],file.filename)
	file.save(save_path)
	reader=PdfReader(save_path)
	extracted_text=""
	for page in reader.pages:
		text=page.extract_text()
		if text:
			extracted_text+=text + "\n"
	output_text_path=os.path.join(app.config['OUTPUT_FOLDER'],'extracted_text.txt')
	with open(output_text_path,'w',encoding='utf-8') as output_file:
		output_file.write(extracted_text)
	return "Text extracted and saved  successfully"
@app.route('/protect-pdf',methods=['POST'])
def protect_Pdf():
	file=request.files['protect_pdf']
	password=request.form['pdf_password']
	if file.filename=='':
		return "No file is selected"
	if password=='':
		return "Please provide a password"
	save_path=os.path.join(app.config['UPLOAD_FOLDER'],file.filename)
	file.save(save_path)
	reader=PdfReader(save_path)
	writer=PdfWriter()
	for page in reader.pages:
		writer.add_page(page)
	writer.encrypt(password)
	output_filename=f"protected_{file.filename}"
	output_path=os.path.join(app.config['OUTPUT_FOLDER'], output_filename)
	with open(output_path,'wb') as outptut_file:
		writer.write(outptut_file)
	return "password protected PDF saved  successfully"
	
if __name__ == '__main__':
	app.run(debug=True)




