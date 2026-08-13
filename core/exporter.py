import pandas as pd
import logging

class DataExporter:
    @staticmethod
    def to_csv(data, filename="output_data.csv"):
        if not data:
            logging.warning("No hay datos para exportar.")
            return False
            
        df = pd.DataFrame(data)
        df.to_csv(filename, index=False, encoding='utf-8-sig')
        logging.info(f"Datos exportados exitosamente a {filename}")
        return True