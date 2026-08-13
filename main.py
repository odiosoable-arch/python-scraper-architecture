from core.scraper import DataScraper
from core.exporter import DataExporter

def main():
    target_url = "https://ejemplo.com" 
    scraper = DataScraper(base_url=target_url)
    soup = scraper.fetch_page()
    extracted_data = scraper.extract_data(soup)
    
    if extracted_data:
        DataExporter.to_csv(extracted_data, "clientes_b2b.csv")

if __name__ == "__main__":
    main()