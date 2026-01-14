"""
Máquina de Línguas - LEXICON
Implementação de Edit Distance (Distância de Levenshtein) com análise de performance
"""

import sys
import time
import tracemalloc
from typing import Tuple, List
import platform


class LexiconDistance:
    """
    Classe para calcular a distância mínima de transformação entre duas palavras
    usando programação dinâmica (Edit Distance/Levenshtein Distance)
    """
    
    def __init__(self, word1: str, word2: str):
        self.word1 = word1
        self.word2 = word2
        self.matrix = None
        self.execution_time = 0
        self.memory_peak = 0
        self.distance = 0
        
    def calculate_distance(self) -> int:
        """
        Calcula a distância de edição usando programação dinâmica.
        
        Operações permitidas:
        - Inserção de um caractere
        - Deleção de um caractere
        - Substituição de um caractere
        
        Returns:
            int: O custo mínimo de transformação
        """
        # Inicia medição de performance
        tracemalloc.start()
        start_time = time.perf_counter()
        
        m, n = len(self.word1), len(self.word2)
        
        # Cria matriz de programação dinâmica
        dp = [[0] * (n + 1) for _ in range(m + 1)]
        
        # Inicializa primeira linha e coluna
        for i in range(m + 1):
            dp[i][0] = i
        for j in range(n + 1):
            dp[0][j] = j
        
        # Preenche a matriz
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if self.word1[i - 1] == self.word2[j - 1]:
                    dp[i][j] = dp[i - 1][j - 1]
                else:
                    dp[i][j] = 1 + min(
                        dp[i - 1][j],      # Deleção
                        dp[i][j - 1],      # Inserção
                        dp[i - 1][j - 1]   # Substituição
                    )
        
        # Armazena a matriz para rastreamento
        self.matrix = dp
        self.distance = dp[m][n]
        
        # Finaliza medição de performance
        end_time = time.perf_counter()
        current, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        
        self.execution_time = end_time - start_time
        self.memory_peak = peak / (1024 * 1024)  # Converte para MB
        
        return self.distance
    
    def get_transformation_steps(self) -> List[str]:
        """
        Rastreia a matriz para obter os passos de transformação.
        
        Returns:
            List[str]: Lista de operações necessárias
        """
        if self.matrix is None:
            return []
        
        steps = []
        i, j = len(self.word1), len(self.word2)
        
        while i > 0 or j > 0:
            if i > 0 and j > 0 and self.word1[i - 1] == self.word2[j - 1]:
                steps.append(f"Mantém '{self.word1[i - 1]}'")
                i -= 1
                j -= 1
            elif i > 0 and j > 0 and self.matrix[i - 1][j - 1] < self.matrix[i][j]:
                steps.append(f"Substitui '{self.word1[i - 1]}' por '{self.word2[j - 1]}'")
                i -= 1
                j -= 1
            elif j > 0 and self.matrix[i][j - 1] < self.matrix[i][j]:
                steps.append(f"Insere '{self.word2[j - 1]}'")
                j -= 1
            else:
                steps.append(f"Deleta '{self.word1[i - 1]}'")
                i -= 1
        
        return list(reversed(steps))
    
    def get_statistics(self) -> dict:
        """
        Retorna estatísticas de performance e análise.
        
        Returns:
            dict: Dicionário com estatísticas detalhadas
        """
        if self.matrix is None:
            return {}
        
        m, n = len(self.word1), len(self.word2)
        
        return {
            'word1': self.word1,
            'word2': self.word2,
            'word1_length': m,
            'word2_length': n,
            'distance': self.distance,
            'similarity_percentage': ((1 - self.distance / max(m, n)) * 100) if max(m, n) > 0 else 100,
            'matrix_size': (m + 1) * (n + 1),
            'matrix_memory_bytes': ((m + 1) * (n + 1) * 8),  # 8 bytes por inteiro
            'execution_time_ms': self.execution_time * 1000,
            'memory_peak_mb': self.memory_peak,
            'cpu_info': platform.processor(),
            'platform': platform.system(),
        }


def load_words(filename: str) -> Tuple[str, str]:
    """
    Carrega duas palavras de um arquivo de texto.
    
    Args:
        filename: Caminho do arquivo
        
    Returns:
        Tuple[str, str]: As duas palavras
    """
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            lines = [line.strip() for line in f.readlines() if line.strip()]
            if len(lines) < 2:
                raise ValueError("O arquivo deve conter pelo menos 2 palavras")
            return lines[0], lines[1]
    except FileNotFoundError:
        raise FileNotFoundError(f"Arquivo '{filename}' não encontrado")


def main():
    """
    Função principal do programa.
    """
    print("=" * 70)
    print("MÁQUINA DE LÍNGUAS - LEXICON")
    print("Cálculo de Distância de Edição (Levenshtein Distance)")
    print("=" * 70)
    print()
    
    # Carrega palavras
    try:
        word1, word2 = load_words('words_to_compare.txt')
    except (FileNotFoundError, ValueError) as e:
        print(f"Erro ao carregar arquivo: {e}")
        print("\nCriando exemplo com palavras padrão...")
        word1 = "internacionalização"
        word2 = "interdimensionalidade"
    
    print(f"Palavra 1: {word1}")
    print(f"Palavra 2: {word2}")
    print()
    
    # Calcula distância
    print("Calculando distância de edição...")
    lexicon = LexiconDistance(word1, word2)
    distance = lexicon.calculate_distance()
    
    # Obtém estatísticas
    stats = lexicon.get_statistics()
    
    # Exibe resultados
    print("\n" + "=" * 70)
    print("RESULTADOS")
    print("=" * 70)
    print(f"Distância de Edição (custo mínimo): {distance}")
    print(f"Similaridade: {stats['similarity_percentage']:.2f}%")
    print()
    
    # Exibe estatísticas de performance
    print("-" * 70)
    print("ANÁLISE DE PERFORMANCE")
    print("-" * 70)
    print(f"Tamanho da Palavra 1: {stats['word1_length']} caracteres")
    print(f"Tamanho da Palavra 2: {stats['word2_length']} caracteres")
    print(f"Dimensões da Matriz DP: {stats['word1_length'] + 1} x {stats['word2_length'] + 1}")
    print(f"Elementos na Matriz: {stats['matrix_size']:,}")
    print(f"Memória da Matriz: {stats['matrix_memory_bytes']:,} bytes ({stats['matrix_memory_bytes'] / 1024:.2f} KB)")
    print(f"Memória Total Utilizada: {stats['memory_peak_mb']:.4f} MB")
    print(f"Tempo de Execução: {stats['execution_time_ms']:.4f} ms")
    print()
    
    # Exibe informações do sistema
    print("-" * 70)
    print("INFORMAÇÕES DO SISTEMA")
    print("-" * 70)
    print(f"Plataforma: {stats['platform']}")
    print(f"Processador: {stats['cpu_info']}")
    print()
    
    # Exibe passos de transformação
    print("-" * 70)
    print("PASSOS DE TRANSFORMAÇÃO")
    print("-" * 70)
    steps = lexicon.get_transformation_steps()
    for i, step in enumerate(steps, 1):
        print(f"{i:3d}. {step}")
    print()
    
    # Análise de escalabilidade
    print("-" * 70)
    print("ANÁLISE DE ESCALABILIDADE")
    print("-" * 70)
    complexity_time = f"O(n × m) = O({stats['word1_length']} × {stats['word2_length']}) = {stats['matrix_size']:,} operações"
    complexity_space = f"O(n × m) = O({stats['word1_length']} × {stats['word2_length']}) = {stats['matrix_size']:,} células"
    print(f"Complexidade Temporal: {complexity_time}")
    print(f"Complexidade Espacial: {complexity_space}")
    print()
    
    # Conclusões
    print("-" * 70)
    print("CONCLUSÕES TÉCNICAS")
    print("-" * 70)
    if stats['similarity_percentage'] > 80:
        conclusion = "As palavras são muito similares"
    elif stats['similarity_percentage'] > 50:
        conclusion = "As palavras têm uma similaridade moderada"
    else:
        conclusion = "As palavras são muito diferentes"
    
    print(f"• {conclusion} (similaridade: {stats['similarity_percentage']:.2f}%)")
    print(f"• O uso de Programação Dinâmica evita cálculos redundantes")
    print(f"• A abordagem escalou bem para palavras de {max(stats['word1_length'], stats['word2_length'])} caracteres")
    print(f"• Memória utilizada foi razoável: {stats['memory_peak_mb']:.4f} MB")
    print()


if __name__ == '__main__':
    main()
