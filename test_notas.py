"""Testes de validação do Sistema de Gerenciamento de Notas.

Valida as funções definidas em sistema_notas.py, cobrindo as condições
normais de aprovação e reprovação, o caso extremo da lista de notas vazia
e o acionamento do limitador com média de corte igual a zero.
"""

from sistema_notas import (
    inicializar_sistema,
    cadastrar_estudante,
    calcular_media,
    verificar_aprovacao,
)


def executar_testes():
    """Executa a suíte de testes, validando cada função do sistema."""

    # --- Condição normal de APROVAÇÃO ---
    media_aprovado = calcular_media([8.0, 9.0, 10.0])        # 9.0
    assert verificar_aprovacao(media_aprovado) is True

    # --- Condição normal de REPROVAÇÃO ---
    media_reprovado = calcular_media([4.0, 5.0, 6.0])        # 5.0
    assert verificar_aprovacao(media_reprovado) is False

    # --- Limite exato (média igual à nota de corte padrão) ---
    assert verificar_aprovacao(7.0) is True

    # --- Caso extremo: lista de notas vazia (não pode quebrar) ---
    assert calcular_media([]) == 0.0

    # --- Acionamento do limitador: média de corte igual a zero ---
    assert verificar_aprovacao(0.0, media_minima=0.0) is True
    assert verificar_aprovacao(5.0, media_minima=0.0) is True

    # --- Cadastro válido ---
    turma = inicializar_sistema()
    cadastrar_estudante(turma, 'Ana Souza', [8.0, 9.0])
    assert len(turma) == 1
    assert turma[0]['nome'] == 'Ana Souza'

    # --- Cadastro inválido: nota fora do intervalo (deve lançar ValueError) ---
    try:
        cadastrar_estudante(inicializar_sistema(), 'Bruno', [11.0])
        assert False, 'nota inválida deveria lançar ValueError'
    except ValueError:
        pass

    print('Todos os testes passaram com sucesso!')


if __name__ == '__main__':
    executar_testes()
