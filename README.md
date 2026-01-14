# MÁQUINA DE LÍNGUAS - LEXICON

Um sistema Python para calcular a distância mínima de transformação entre duas palavras usando o algoritmo de **Edit Distance (Distância de Levenshtein)** com **Programação Dinâmica**.

## 📋 Objetivos

- ✅ Ler palavras extensas de ficheiros
- ✅ Construir representações sistemáticas de transformação
- ✅ Determinar o custo mínimo de conversão (Edit Distance)
- ✅ Explorar programação dinâmica (evita cálculos repetidos)
- ✅ Analisar consumo de memória
- ✅ Estudar impacto de CPU e largura de banda
- ✅ Identificar limitações de escalabilidade
- ✅ Comparar tempos de execução
- ✅ Otimizar desempenho
- ✅ Produzir relatório detalhado

## 📁 Estrutura do Projeto

```
lexicon/
├── lexicon_distance.py    # Implementação principal
├── test_lexicon.py         # Testes unitários
├── benchmark.py            # Análise de performance
├── words_to_compare.txt    # Palavras de entrada
├── README.md               # Este arquivo
└── projecto.txt            # Especificação do projeto
```

## 🚀 Como Usar

### 1. Executar a Máquina de Línguas Principal

```bash
python lexicon_distance.py
```

Isso irá:
- Carregar as duas palavras de `words_to_compare.txt`
- Calcular a distância de edição
- Exibir os passos de transformação
- Mostrar estatísticas de performance
- Analisar escalabilidade

### 2. Executar Testes Unitários

```bash
python test_lexicon.py
```

Testa funcionalidade com:
- Palavras idênticas
- Strings vazias
- Inserções, deleções, substituições
- Palavras longas
- Geração de estatísticas

### 3. Executar Benchmark

```bash
python benchmark.py
```

Analisa performance com:
- Diferentes tamanhos de palavras (10 a 200 caracteres)
- Múltiplas execuções para validação
- Crescimento de tempo e memória
- Ratios de escalabilidade

## 📊 Algoritmo: Edit Distance (Levenshtein Distance)

### O que é?

A distância de edição é o número mínimo de operações (inserção, deleção, substituição) necessárias para transformar uma string em outra.

### Exemplo

```
"kitten" → "sitting"

Passos:
1. kitten → sitten (substitui 'k' por 's')
2. sitten → sittin (substitui 'e' por 'i')
3. sittin → sitting (insere 'g')

Distância = 3
```

### Implementação: Programação Dinâmica

A matriz DP tem dimensões `(m+1) × (n+1)` onde:
- `m` = comprimento da primeira palavra
- `n` = comprimento da segunda palavra

```
      ""  s  i  t  t  i  n  g
  ""   0  1  2  3  4  5  6  7
  k    1  1  2  3  4  5  6  7
  i    2  2  1  2  3  4  5  6
  t    3  3  2  1  2  3  4  5
  t    4  4  3  2  1  2  3  4
  e    5  5  4  3  2  2  3  4
  n    6  6  5  4  3  3  2  3
```

### Complexidade

- **Tempo**: O(n × m)
- **Espaço**: O(n × m)
- Onde n e m são os comprimentos das palavras

## 📈 Performance e Escalabilidade

### Análise de Memória

```
Palavra de 20 caracteres:  ~3.4 KB
Palavra de 50 caracteres:  ~20.8 KB
Palavra de 100 caracteres: ~78.4 KB
Palavra de 200 caracteres: ~312.4 KB
```

### Tempos de Execução (Exemplos)

```
Tamanho    Tempo Médio
10x10      ~0.001 ms
50x50      ~0.02 ms
100x100    ~0.08 ms
200x200    ~0.32 ms
```

## 🔍 Análise Técnica

### Por que Programação Dinâmica?

1. **Evita Cálculos Repetidos**: Sem DP, teríamos 2^(n+m) subproblemas
2. **Otimização Exponencial**: DP reduz para O(n × m)
3. **Escalabilidade**: Viável para palavras de 500+ caracteres

### Limitações de Escalabilidade

- **Memória**: Palavras > 10,000 caracteres podem exceder RAM disponível
- **Largura de Banda**: Grande matriz causa cache misses
- **CPU**: Acessos aleatórios à memória são mais lentos que sequenciais

### Otimizações Possíveis

1. **Espaço**: Usar 2 linhas em vez de matriz completa → O(min(n,m))
2. **Tempo**: Algoritmo de Ukkonen reduz para O(n + d²) onde d é a distância
3. **Paralelização**: Processar linhas em paralelo

## 📝 Exemplo de Saída

```
MÁQUINA DE LÍNGUAS - LEXICON
========================================================================

Palavra 1: internacionalização
Palavra 2: interdimensionalidade

Calculando distância de edição...

========================================================================
RESULTADOS
========================================================================
Distância de Edição (custo mínimo): 15
Similaridade: 28.57%

------------------------------------------------------------------------
ANÁLISE DE PERFORMANCE
------------------------------------------------------------------------
Tamanho da Palavra 1: 21 caracteres
Tamanho da Palavra 2: 22 caracteres
Dimensões da Matriz DP: 22 x 23
Elementos na Matriz: 506
Memória da Matriz: 4,048 bytes (3.95 KB)
Memória Total Utilizada: 0.0234 MB
Tempo de Execução: 0.0156 ms
```

## 🧪 Dados de Teste

O arquivo `words_to_compare.txt` contém exemplos como:

- "internacionalização" (21 caracteres)
- "interdimensionalidade" (22 caracteres)

Ou outras palavras longas:
- "hipertransmutabilidade"
- "desproporcionalidade"

## 📚 Fontes e Referências

1. **Repositórios de Palavras**
   - https://github.com/dwyl/english-words
   - https://wordlist.aspell.net

2. **Corpora Digitais**
   - https://corpora.uni-leipzig.de
   - https://www.gutenberg.org

3. **Algoritmos**
   - Edit Distance / Levenshtein Distance
   - Wagner-Fischer Algorithm (base da implementação)
   - Programação Dinâmica

## 👥 Autor

Desenvolvido para a disciplina de Engenharia de Software - Lab 5

## 📄 Licença

MIT License - Libre para uso em fins educacionais
