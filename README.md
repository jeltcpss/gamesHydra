# 🧹 Mesclador Limpo de Arquivos JSON

Script Python para mesclar múltiplos arquivos JSON em um único arquivo limpo, removendo informações desnecessárias.

## 📋 Características

- ✅ **Estrutura limpa** - Apenas dados essenciais
- ✅ **Remoção de duplicatas** por URIs idênticas
- ✅ **Ordenação por data** (mais recente primeiro)
- ✅ **Sem metadados extras** - Sem metadata, statistics, etc.
- ✅ **Sem informações da fonte** - Sem `_source`, `file`, etc.

## 🚀 Como Usar

### Uso Básico
```bash
python merge_json_clean.py
```

### Com nome personalizado
```bash
python merge_json_clean.py --output meus_jogos.json
```

### Comprimido (arquivo menor)
```bash
python merge_json_clean.py --compress
```

## 📊 Argumentos Disponíveis

| Argumento | Descrição | Padrão |
|-----------|-----------|--------|
| `--output, -o` | Arquivo de saída | `merged_games.json` |
| `--duplicate-method, -d` | Método de duplicatas (`uris`, `title`, `none`) | `uris` |
| `--keep-duplicates` | Manter downloads duplicados | `False` |
| `--no-sort` | Não ordenar por data | `False` |
| `--compress` | Comprimir saída (sem indentação) | `False` |

## 📁 Estrutura de Saída

### Arquivo Gerado
```json
{
  "name": "Merged Games",
  "downloads": [
    {
      "title": "Nome do Jogo",
      "fileSize": "1.2 GB",
      "uris": ["https://link1.com", "https://link2.com"],
      "uploadDate": "2025-01-15T10:30:00.000Z"
    }
  ]
}
```

### O que NÃO está incluído:
- ❌ `metadata`
- ❌ `statistics`
- ❌ `size_distribution`
- ❌ `date_distribution`
- ❌ `_source` com informações da fonte
- ❌ `file` com caminho do arquivo
- ❌ `added_at` com timestamp

## 🎯 Métodos de Remoção de Duplicatas

### 1. Por URIs (Padrão) - RECOMENDADO
Remove apenas quando as URLs são completamente idênticas:
```bash
python merge_json_clean.py --duplicate-method uris
```

### 2. Por Título
Remove quando os títulos são iguais:
```bash
python merge_json_clean.py --duplicate-method title
```

### 3. Sem Remoção
Mantém todos os downloads:
```bash
python merge_json_clean.py --keep-duplicates
```

## 📈 Exemplos de Uso

### 1. Mesclagem Básica
```bash
python merge_json_clean.py
```
**Resultado**: Arquivo `merged_games.json` com estrutura limpa

### 2. Arquivo Comprimido
```bash
python merge_json_clean.py --compress --output jogos_compacto.json
```
**Resultado**: Arquivo menor, sem indentação

### 3. Sem Remoção de Duplicatas
```bash
python merge_json_clean.py --keep-duplicates
```
**Resultado**: Mantém todos os downloads

### 4. Por Título
```bash
python merge_json_clean.py --duplicate-method title
```
**Resultado**: Remove duplicatas por título igual

## 🔍 Como Funciona a Remoção

### Por URIs (Recomendado)
```json
// MANTIDO - URIs diferentes
{
  "title": "GTA V",
  "uris": ["https://link1.com/gta5"]
}
{
  "title": "GTA V", 
  "uris": ["https://link2.com/gta5"]
}

// REMOVIDO - URIs idênticas
{
  "title": "GTA V",
  "uris": ["https://link1.com/gta5"]
}
{
  "title": "Grand Theft Auto V",
  "uris": ["https://link1.com/gta5"]
}
```

## ⚡ Vantagens

1. **Simplicidade**: Estrutura limpa e direta
2. **Eficiência**: Sem dados desnecessários
3. **Precisão**: URIs idênticas para duplicatas reais
4. **Compatibilidade**: Funciona com qualquer formato JSON
5. **Flexibilidade**: Múltiplas opções de configuração

## 📝 Requisitos

- Python 3.6+
- Bibliotecas padrão (json, glob, os, argparse, datetime)

## 🎯 Recomendações

- **Para uso geral**: `python merge_json_clean.py`
- **Para arquivo pequeno**: `python merge_json_clean.py --compress`
- **Para preservar tudo**: `python merge_json_clean.py --keep-duplicates`

## 📊 Resultado Típico

```
🧹 MESCLADOR LIMPO DE ARQUIVOS JSON
============================================================
📋 Características:
   - Estrutura limpa (apenas name e downloads)
   - Sem metadados desnecessários
   - Sem informações da fonte
   - Sem estatísticas extras
============================================================

🔍 Procurando arquivos JSON em: .
📁 Encontrados 11 arquivos JSON:
   - atop-games.json
   - dodi.json
   - empress.json
   - fitgirl.json
   - onlineFix.json
   - onlinefix(RU).json
   - rutracker.json
   - shisuyssource.json
   - SteamRip.json
   - xatab.json

📂 Processando: atop-games.json
   🗑️  Removidos 124 downloads com URIs idênticas
   ✅ 2763 downloads adicionados

📅 Ordenando downloads por data...

✅ Arquivo mesclado salvo como: merged_games.json
📊 Estatísticas finais:
   - Fontes processadas: 11
   - Downloads totais: 176179
   - Duplicatas removidas: 89018
   - Método: uris

🎉 Processo concluído com sucesso!
📁 Arquivo gerado com estrutura limpa:
   - name: Nome do arquivo
   - downloads: Array com os downloads
   - Cada download: title, fileSize, uris, uploadDate
``` 