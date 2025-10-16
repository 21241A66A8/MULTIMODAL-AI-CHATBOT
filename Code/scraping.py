import requests
from bs4 import BeautifulSoup
import os
from docx import Document
from fpdf import FPDF

def scrape_website(url, output_format='md'):
    response = requests.get(url)
    if response.status_code != 200:
        print("Failed to retrieve the webpage")
        return

    soup = BeautifulSoup(response.text, 'html.parser')
    document = []

    title = soup.title.string if soup.title else "Untitled Document"
    document.append(f"# {title}\n")

    for i in range(1, 7):
        for heading in soup.find_all(f'h{i}'):
            document.append(f"{'#' * i} {heading.get_text(strip=True)}\n")

    for para in soup.find_all('p'):
        document.append(f"{para.get_text(strip=True)}\n")

    document.append("## Links\n")
    for link in soup.find_all('a', href=True):
        document.append(f"- [{link.get_text(strip=True)}]({link['href']})\n")

    document.append("## Images\n")
    for img in soup.find_all('img', src=True):
        alt_text = img.get('alt', 'No description')
        document.append(f"![{alt_text}]({img['src']})\n")

    content = '\n'.join(document)

    if output_format == 'md':
        with open("scraped_content.md", "w", encoding="utf-8") as file:
            file.write(content)
        print("Saved as scraped_content.md")
    elif output_format == 'docx':
        doc = Document()
        for line in document:
            doc.add_paragraph(line)
        doc.save("scraped_content.docx")
        print("Saved as scraped_content.docx")
    elif output_format == 'pdf':
        pdf = FPDF()
        pdf.set_auto_page_break(auto=True, margin=15)
        pdf.add_page()
        pdf.set_font("Arial", size=12)

        for line in document:
            pdf.multi_cell(0, 10, line.encode('latin-1', 'replace').decode('latin-1'))
            pdf.ln()

        pdf.output("scraped_content.pdf")
        print("Saved as scraped_content.pdf")

url = input("Enter website URL: ")
scrape_website(url, output_format='pdf')