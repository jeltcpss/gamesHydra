#!/usr/bin/env python3
"""
Script limpo para mesclar arquivos JSON - apenas dados essenciais.
"""

import json
import glob
import os
import argparse
from datetime import datetime

class CleanJSONMerger:
    def __init__(self, input_dir=".", output_file="merged_games.json", 
                 remove_duplicates=True, duplicate_method="uris", 
                 sort_by_date=True, compress_output=False):
        self.input_dir = input_dir
        self.output_file = output_file
        self.remove_duplicates = remove_duplicates
        self.duplicate_method = duplicate_method  # "uris", "title", "none"
        self.sort_by_date = sort_by_date
        self.compress_output = compress_output
        
        self.stats = {
            "total_files": 0,
            "total_downloads": 0,
            "duplicates_removed": 0
        }
    
    def parse_date(self, date_str):
        """Tenta fazer parse da data de upload."""
        if not date_str:
            return None
        
        try:
            if 'T' in date_str:
                date_str = date_str.split('T')[0]
            return datetime.strptime(date_str, '%Y-%m-%d')
        except:
            return None
    
    def sort_downloads(self, downloads):
        """Ordena downloads por data de upload (mais recente primeiro)."""
        def get_sort_key(download):
            date_str = download.get("uploadDate", "")
            date = self.parse_date(date_str)
            return date if date else datetime.min
        
        return sorted(downloads, key=get_sort_key, reverse=True)
    
    def remove_duplicates_by_uris(self, downloads):
        """Remove downloads com URIs completamente idênticas."""
        seen_uri_sets = set()
        unique_downloads = []
        duplicates_removed = 0
        
        for download in downloads:
            uris = download.get("uris", [])
            uris_sorted = sorted(uris)
            uris_tuple = tuple(uris_sorted)
            
            if uris_tuple not in seen_uri_sets:
                seen_uri_sets.add(uris_tuple)
                unique_downloads.append(download)
            else:
                duplicates_removed += 1
        
        self.stats["duplicates_removed"] += duplicates_removed
        return unique_downloads
    
    def remove_duplicates_by_title(self, downloads):
        """Remove downloads duplicados baseado no título."""
        seen_titles = set()
        unique_downloads = []
        duplicates_removed = 0
        
        for download in downloads:
            title = download.get("title", "").strip().lower()
            if title and title not in seen_titles:
                seen_titles.add(title)
                unique_downloads.append(download)
            else:
                duplicates_removed += 1
        
        self.stats["duplicates_removed"] += duplicates_removed
        return unique_downloads
    
    def standardize_download(self, download):
        """Padroniza a estrutura de um download."""
        return {
            "title": download.get("title", ""),
            "fileSize": download.get("fileSize", ""),
            "uris": download.get("uris", []),
            "uploadDate": download.get("uploadDate", "")
        }
    
    def merge_files(self):
        """Mescla todos os arquivos JSON."""
        print(f"🔍 Procurando arquivos JSON em: {self.input_dir}")
        
        json_files = glob.glob(os.path.join(self.input_dir, "*.json"))
        
        if not json_files:
            print("❌ Nenhum arquivo JSON encontrado!")
            return False
        
        print(f"📁 Encontrados {len(json_files)} arquivos JSON:")
        for file in json_files:
            print(f"   - {os.path.basename(file)}")
        
        all_downloads = []
        
        # Processa cada arquivo
        for json_file in json_files:
            try:
                print(f"\n📂 Processando: {os.path.basename(json_file)}")
                
                with open(json_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                
                downloads = data.get("downloads", [])
                
                # Padroniza estrutura
                standardized_downloads = []
                for download in downloads:
                    standardized = self.standardize_download(download)
                    standardized_downloads.append(standardized)
                
                # Remove duplicatas se solicitado
                if self.remove_duplicates:
                    original_count = len(standardized_downloads)
                    
                    if self.duplicate_method == "uris":
                        downloads = self.remove_duplicates_by_uris(standardized_downloads)
                        method_name = "URIs idênticas"
                    elif self.duplicate_method == "title":
                        downloads = self.remove_duplicates_by_title(standardized_downloads)
                        method_name = "títulos duplicados"
                    else:
                        downloads = standardized_downloads
                        method_name = "nenhum"
                    
                    removed = original_count - len(downloads)
                    if removed > 0:
                        print(f"   🗑️  Removidos {removed} downloads com {method_name}")
                else:
                    downloads = standardized_downloads
                
                all_downloads.extend(downloads)
                self.stats["total_files"] += 1
                self.stats["total_downloads"] += len(downloads)
                
                print(f"   ✅ {len(downloads)} downloads adicionados")
                
            except json.JSONDecodeError as e:
                print(f"   ❌ Erro ao decodificar JSON em {json_file}: {e}")
            except Exception as e:
                print(f"   ❌ Erro ao processar {json_file}: {e}")
        
        # Ordena por data se solicitado
        if self.sort_by_date:
            print("\n📅 Ordenando downloads por data...")
            all_downloads = self.sort_downloads(all_downloads)
        
        # Cria arquivo final - ESTRUTURA LIMPA
        merged_data = {
            "name": "Merged Games",
            "downloads": all_downloads
        }
        
        # Salva arquivo
        try:
            indent = None if self.compress_output else 2
            with open(self.output_file, 'w', encoding='utf-8') as f:
                json.dump(merged_data, f, indent=indent, ensure_ascii=False)
            
            print(f"\n✅ Arquivo mesclado salvo como: {self.output_file}")
            print(f"📊 Estatísticas finais:")
            print(f"   - Fontes processadas: {self.stats['total_files']}")
            print(f"   - Downloads totais: {len(all_downloads)}")
            print(f"   - Duplicatas removidas: {self.stats['duplicates_removed']}")
            
            if self.remove_duplicates:
                print(f"   - Método: {self.duplicate_method}")
            
            return True
            
        except Exception as e:
            print(f"❌ Erro ao salvar arquivo: {e}")
            return False

def main():
    parser = argparse.ArgumentParser(description="Mesclador limpo de arquivos JSON")
    parser.add_argument("--input-dir", "-i", default=".", 
                       help="Diretório com arquivos JSON (padrão: atual)")
    parser.add_argument("--output", "-o", default="merged_games.json",
                       help="Arquivo de saída (padrão: merged_games.json)")
    parser.add_argument("--duplicate-method", "-d", choices=["uris", "title", "none"], 
                       default="uris", help="Método de remoção de duplicatas (padrão: uris)")
    parser.add_argument("--keep-duplicates", action="store_true",
                       help="Manter downloads duplicados")
    parser.add_argument("--no-sort", action="store_true",
                       help="Não ordenar por data")
    parser.add_argument("--compress", action="store_true",
                       help="Comprimir saída (sem indentação)")
    
    args = parser.parse_args()
    
    print("🧹 MESCLADOR LIMPO DE ARQUIVOS JSON")
    print("="*60)
    print("📋 Características:")
    print("   - Estrutura limpa (apenas name e downloads)")
    print("   - Sem metadados desnecessários")
    print("   - Sem informações da fonte")
    print("   - Sem estatísticas extras")
    print("="*60)
    
    merger = CleanJSONMerger(
        input_dir=args.input_dir,
        output_file=args.output,
        remove_duplicates=not args.keep_duplicates,
        duplicate_method=args.duplicate_method,
        sort_by_date=not args.no_sort,
        compress_output=args.compress
    )
    
    success = merger.merge_files()
    
    if success:
        print("\n🎉 Processo concluído com sucesso!")
        print("📁 Arquivo gerado com estrutura limpa:")
        print("   - name: Nome do arquivo")
        print("   - downloads: Array com os downloads")
        print("   - Cada download: title, fileSize, uris, uploadDate")
    else:
        print("\n❌ Processo falhou!")

if __name__ == "__main__":
    main() 