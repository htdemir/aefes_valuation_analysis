import os
import pandas as pd


def extract_years(series):
    """Excel hücrelerindeki tarih formatlarından yılları güvenle çeker."""
    return pd.to_datetime(series).dt.year.tolist()


class AEFESDataLoader:
    def __init__(self, file_path="AEFES.xlsx"):
        if not os.path.exists(file_path):
            if os.path.exists(os.path.join("..", file_path)):
                file_path = os.path.join("..", file_path)
            else:
                raise FileNotFoundError(f"{file_path} dosyası bulunamadı!")
                
        self.file_path = file_path
        self.excel_file = pd.ExcelFile(self.file_path)

    def load_financial_reports(self):
        """Financial Reports sayfasını okur ve temizler."""
        df = pd.read_excel(self.excel_file, sheet_name="Financial Reports", header=None)
        years = extract_years(df.iloc[8, 1:7])
        
        data = df.iloc[9:, 0:7].copy()
        data.columns = ["Item"] + years
        data = data.dropna(subset=["Item"]).reset_index(drop=True)
        data["Item"] = data["Item"].str.strip()
        return data

    def load_ratios(self):
        """4.B. Ratio Analysis sayfasını okur."""
        df = pd.read_excel(self.excel_file, sheet_name="4.B. Ratio Analysis", header=None)
        years = extract_years(df.iloc[5, 1:7])
        
        data = df.iloc[6:30, 0:7].copy()
        data.columns = ["Ratio"] + years
        data = data.dropna(subset=["Ratio"]).reset_index(drop=True)
        data["Ratio"] = data["Ratio"].str.strip()
        data = data[data[years[0]].notna()].reset_index(drop=True)
        return data

    def load_market_multiples(self):
        """4.C. Common Stock Data sayfasını okur."""
        df = pd.read_excel(self.excel_file, sheet_name="4.C. Common Stock Data", header=None)
        years = extract_years(df.iloc[7, 1:7])
        
        data = df.iloc[8:, 0:7].copy()
        data.columns = ["Metric"] + years
        data = data.dropna(subset=["Metric"]).reset_index(drop=True)
        data["Metric"] = data["Metric"].str.strip()
        data = data[data[years[0]].notna()].reset_index(drop=True)
        return data

    def load_characteristic_line(self):
        """4.C. Characteristic Line sayfasındaki metrikleri okur."""
        df = pd.read_excel(self.excel_file, sheet_name="4.C. Characteristic Line ", header=None)
        data = df.iloc[4:8, 0:2].copy()
        data.columns = ["Parameter", "Value"]
        data["Parameter"] = data["Parameter"].str.strip()
        return data


if __name__ == "__main__":
    loader = AEFESDataLoader()
    print("--- 1. Oran Analizi ---")
    print(loader.load_ratios().head())
    
    print("\n--- 2. Piyasa Çarpanları ---")
    print(loader.load_market_multiples().head())
    
    print("\n--- 3. Risk Parametreleri ---")
    print(loader.load_characteristic_line())