import requests
import os
import time
from pathlib import Path


class RFCDownloader:
    def __init__(self, config_path='config.yaml'):
        self.config_path = config_path
        self.rfcs_dir = Path('rfc_parser/rfcs')
        self.rfcs_dir.mkdir(parents=True, exist_ok=True)
        
    def load_config(self):
        import yaml
        with open(self.config_path, 'r', encoding='utf-8') as f:
            return yaml.safe_load(f)
    
    def download_rfc(self, rfc_number, url):
        """下载单个RFC文档"""
        file_path = self.rfcs_dir / f'rfc{rfc_number}.txt'
        
        if file_path.exists():
            print(f"RFC {rfc_number} 已存在，跳过下载")
            return file_path
            
        print(f"正在下载 RFC {rfc_number}...")
        try:
            response = requests.get(url, timeout=30)
            response.raise_for_status()
            
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(response.text)
                
            print(f"RFC {rfc_number} 下载成功: {file_path}")
            return file_path
            
        except Exception as e:
            print(f"下载 RFC {rfc_number} 失败: {e}")
            return None
    
    def download_all(self):
        """下载配置中的所有RFC文档"""
        config = self.load_config()
        rfcs = config.get('ospfv2_rfcs', [])
        
        print(f"开始下载 {len(rfcs)} 个OSPFv2相关RFC文档...")
        
        for rfc in rfcs:
            rfc_number = rfc['rfc_number']
            url = rfc['url']
            self.download_rfc(rfc_number, url)
            time.sleep(0.5)
            
        print("所有RFC下载完成!")


if __name__ == '__main__':
    downloader = RFCDownloader()
    downloader.download_all()
