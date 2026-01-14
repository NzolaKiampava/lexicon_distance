"""
Testes unitários para a máquina de línguas LEXICON
"""

import unittest
from lexicon_distance import LexiconDistance


class TestLexiconDistance(unittest.TestCase):
    """Testes para o cálculo de distância de edição"""
    
    def test_identical_words(self):
        """Palavras idênticas devem ter distância 0"""
        lexicon = LexiconDistance("test", "test")
        distance = lexicon.calculate_distance()
        self.assertEqual(distance, 0)
    
    def test_empty_string(self):
        """Distância de string vazia para 'abc' é 3"""
        lexicon = LexiconDistance("", "abc")
        distance = lexicon.calculate_distance()
        self.assertEqual(distance, 3)
    
    def test_insertion(self):
        """Teste de inserção de caracteres"""
        lexicon = LexiconDistance("cat", "cats")
        distance = lexicon.calculate_distance()
        self.assertEqual(distance, 1)
    
    def test_deletion(self):
        """Teste de deleção de caracteres"""
        lexicon = LexiconDistance("cats", "cat")
        distance = lexicon.calculate_distance()
        self.assertEqual(distance, 1)
    
    def test_substitution(self):
        """Teste de substituição de caracteres"""
        lexicon = LexiconDistance("cat", "bat")
        distance = lexicon.calculate_distance()
        self.assertEqual(distance, 1)
    
    def test_multiple_operations(self):
        """Teste com múltiplas operações"""
        lexicon = LexiconDistance("kitten", "sitting")
        distance = lexicon.calculate_distance()
        self.assertEqual(distance, 3)  # 1 substituição + 2 substituições
    
    def test_long_words(self):
        """Teste com palavras mais longas"""
        word1 = "internacionalização"
        word2 = "interdimensionalidade"
        lexicon = LexiconDistance(word1, word2)
        distance = lexicon.calculate_distance()
        self.assertIsInstance(distance, int)
        self.assertGreaterEqual(distance, 0)
    
    def test_statistics(self):
        """Teste se as estatísticas são calculadas corretamente"""
        lexicon = LexiconDistance("hello", "world")
        lexicon.calculate_distance()
        stats = lexicon.get_statistics()
        
        self.assertIn('distance', stats)
        self.assertIn('similarity_percentage', stats)
        self.assertIn('execution_time_ms', stats)
        self.assertIn('memory_peak_mb', stats)
        self.assertGreaterEqual(stats['memory_peak_mb'], 0)
        self.assertGreaterEqual(stats['execution_time_ms'], 0)
    
    def test_transformation_steps(self):
        """Teste se os passos de transformação são gerados"""
        lexicon = LexiconDistance("cat", "bat")
        lexicon.calculate_distance()
        steps = lexicon.get_transformation_steps()
        
        self.assertIsInstance(steps, list)
        self.assertGreater(len(steps), 0)


class TestPerformance(unittest.TestCase):
    """Testes de performance e escalabilidade"""
    
    def test_scaling_small(self):
        """Teste com palavras pequenas"""
        lexicon = LexiconDistance("abc", "def")
        distance = lexicon.calculate_distance()
        self.assertLessEqual(distance, 3)
    
    def test_scaling_medium(self):
        """Teste com palavras médias"""
        word1 = "programming"
        word2 = "programmer"
        lexicon = LexiconDistance(word1, word2)
        distance = lexicon.calculate_distance()
        self.assertGreater(distance, 0)
        self.assertLess(distance, 15)
    
    def test_scaling_large(self):
        """Teste com palavras grandes"""
        word1 = "internationalization"
        word2 = "internationalization"
        lexicon = LexiconDistance(word1, word2)
        distance = lexicon.calculate_distance()
        self.assertEqual(distance, 0)


if __name__ == '__main__':
    unittest.main()
