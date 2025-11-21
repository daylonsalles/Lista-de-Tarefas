import json
import os
from datetime import datetime, timedelta

# ==================== VARIÁVEIS GLOBAIS ====================
tarefas = []  # Lista principal de tarefas
ARQUIVO_TAREFAS = "tarefas.json"
ARQUIVO_ARQUIVADAS = "tarefas_arquivadas.json"


# ==================== FUNÇÕES AUXILIARES ====================

def carregar_dados(nome_arquivo):
    """
    Carrega dados de um arquivo JSON
    Propósito: Ler dados persistidos e retornar como lista
    Parâmetros: nome_arquivo (str) - caminho do arquivo
    Retorno: list - lista de tarefas ou lista vazia
    """
    print(f"[DEBUG] Executando carregar_dados para: {nome_arquivo}")
    
    try:
        # Verifica se o arquivo existe
        if not os.path.exists(nome_arquivo):
            print(f"[INFO] Arquivo {nome_arquivo} não encontrado. Criando novo arquivo...")
            with open(nome_arquivo, 'w', encoding='utf-8') as arquivo:
                json.dump([], arquivo)
            return []
        
        # Lê o arquivo existente
        with open(nome_arquivo, 'r', encoding='utf-8') as arquivo:
            dados = json.load(arquivo)
            print(f"[INFO] {len(dados)} tarefas carregadas de {nome_arquivo}")
            return dados
            
    except json.JSONDecodeError:
        print(f"[ERRO] Arquivo {nome_arquivo} está corrompido. Criando novo...")
        return []
    except Exception as e:
        print(f"[ERRO] Erro ao carregar dados: {e}")
        return []


def salvar_dados(nome_arquivo, dados):
    """
    Salva dados em um arquivo JSON
    Propósito: Persistir dados das tarefas em disco
    Parâmetros: nome_arquivo (str), dados (list)
    Retorno: bool - True se salvou com sucesso
    """
    print(f"[DEBUG] Executando salvar_dados para: {nome_arquivo}")
    
    try:
        with open(nome_arquivo, 'w', encoding='utf-8') as arquivo:
            json.dump(dados, arquivo, indent=4, ensure_ascii=False)
        print(f"[INFO] Dados salvos com sucesso em {nome_arquivo}")
        return True
    except Exception as e:
        print(f"[ERRO] Erro ao salvar dados: {e}")
        return False


def gerar_id():
    """
    Gera um ID único para nova tarefa
    Propósito: Criar identificador sequencial único
    Parâmetros: nenhum
    Retorno: int - próximo ID disponível
    """
    print("[DEBUG] Executando gerar_id")
    
    if not tarefas:
        return 1
    
    # Retorna o maior ID + 1
    ids_existentes = [tarefa['id'] for tarefa in tarefas]
    return max(ids_existentes) + 1


def validar_prioridade(prioridade):
    """
    Valida se a prioridade informada é válida
    Propósito: Garantir integridade dos dados de prioridade
    Parâmetros: prioridade (str)
    Retorno: bool - True se válida
    """
    prioridades_validas = ["Urgente", "Alta", "Média", "Baixa"]
    return prioridade in prioridades_validas


def validar_origem(origem):
    """
    Valida se a origem informada é válida
    Propósito: Garantir integridade dos dados de origem
    Parâmetros: origem (str)
    Retorno: bool - True se válida
    """
    origens_validas = ["E-mail", "Telefone", "Chamado do Sistema"]
    return origem in origens_validas


def buscar_tarefa_por_id(id_tarefa):
    """
    Busca uma tarefa pelo ID
    Propósito: Localizar tarefa específica na lista
    Parâmetros: id_tarefa (int)
    Retorno: dict ou None - tarefa encontrada ou None
    """
    print(f"[DEBUG] Buscando tarefa com ID: {id_tarefa}")
    
    for tarefa in tarefas:
        if tarefa['id'] == id_tarefa:
            return tarefa
    return None


def formatar_data(data_str):
    """
    Formata string de data para exibição
    Propósito: Converter ISO format para formato legível
    Parâmetros: data_str (str)
    Retorno: str - data formatada
    """
    if not data_str:
        return "N/A"
    
    try:
        data = datetime.fromisoformat(data_str)
        return data.strftime("%d/%m/%Y %H:%M:%S")
    except:
        return data_str


def calcular_tempo_execucao(data_criacao, data_conclusao):
    """
    Calcula tempo entre criação e conclusão
    Propósito: Determinar duração da tarefa
    Parâmetros: data_criacao (str), data_conclusao (str)
    Retorno: str - tempo formatado
    """
    try:
        inicio = datetime.fromisoformat(data_criacao)
        fim = datetime.fromisoformat(data_conclusao)
        diferenca = fim - inicio
        
        dias = diferenca.days
        horas = diferenca.seconds // 3600
        minutos = (diferenca.seconds % 3600) // 60
        
        return f"{dias}d {horas}h {minutos}m"
    except:
        return "N/A"


# ==================== FUNÇÕES PRINCIPAIS ====================

def criar_tarefa():
    """
    Cria uma nova tarefa no sistema
    Propósito: Adicionar nova tarefa à lista com validações
    Parâmetros: nenhum (entrada do usuário)
    Retorno: nenhum
    """
    print("\n[DEBUG] Executando a função criar_tarefa")
    print("=" * 50)
    print(" CRIAR NOVA TAREFA")
    print("=" * 50)
    
    try:
        # Solicita título
        titulo = input("\n→ Título da tarefa (obrigatório): ").strip()
        if not titulo:
            print(" Erro: O título é obrigatório!")
            return
        
        # Solicita descrição
        descricao = input("→ Descrição (opcional): ").strip()
        
        # Solicita prioridade
        print("\nPrioridades disponíveis:")
        print("  1. Urgente")
        print("  2. Alta")
        print("  3. Média")
        print("  4. Baixa")
        
        opcao_prioridade = input("→ Escolha a prioridade (1-4): ").strip()
        prioridades = {"1": "Urgente", "2": "Alta", "3": "Média", "4": "Baixa"}
        
        if opcao_prioridade not in prioridades:
            print(" Erro: Opção de prioridade inválida!")
            return
        
        prioridade = prioridades[opcao_prioridade]
        
        # Solicita origem
        print("\nOrigens disponíveis:")
        print("  1. E-mail")
        print("  2. Telefone")
        print("  3. Chamado do Sistema")
        
        opcao_origem = input("→ Escolha a origem (1-3): ").strip()
        origens = {"1": "E-mail", "2": "Telefone", "3": "Chamado do Sistema"}
        
        if opcao_origem not in origens:
            print(" Erro: Opção de origem inválida!")
            return
        
        origem = origens[opcao_origem]
        
        # Cria a nova tarefa
        nova_tarefa = {
            "id": gerar_id(),
            "titulo": titulo,
            "descricao": descricao,
            "prioridade": prioridade,
            "status": "Pendente",
            "origem": origem,
            "data_criacao": datetime.now().isoformat(),
            "data_conclusao": None
        }
        
        # Adiciona à lista global
        tarefas.append(nova_tarefa)
        
        # Salva automaticamente
        salvar_dados(ARQUIVO_TAREFAS, tarefas)
        
        print(f"\n Tarefa #{nova_tarefa['id']} criada com sucesso!")
        print(f"   Título: {titulo}")
        print(f"   Prioridade: {prioridade}")
        print(f"   Status: Pendente")
        
    except Exception as e:
        print(f" Erro ao criar tarefa: {e}")


def verificar_urgencia():
    """
    Verifica e inicia a tarefa de maior prioridade
    Propósito: Selecionar automaticamente tarefa mais urgente pendente
    Parâmetros: nenhum
    Retorno: nenhum
    """
    print("\n[DEBUG] Executando a função verificar_urgencia")
    print("=" * 50)
    print(" VERIFICAR URGÊNCIA")
    print("=" * 50)
    
    try:
        # Filtra apenas tarefas pendentes
        tarefas_pendentes = [t for t in tarefas if t['status'] == 'Pendente']
        
        if not tarefas_pendentes:
            print("\n Não há tarefas pendentes no momento.")
            return
        
        # Define ordem de prioridade
        ordem_prioridade = ["Urgente", "Alta", "Média", "Baixa"]
        
        # Busca a tarefa mais urgente
        tarefa_urgente = None
        for prioridade in ordem_prioridade:
            for tarefa in tarefas_pendentes:
                if tarefa['prioridade'] == prioridade:
                    tarefa_urgente = tarefa
                    break
            if tarefa_urgente:
                break
        
        if not tarefa_urgente:
            print("\n Nenhuma tarefa disponível para iniciar.")
            return
        
        # Atualiza status para "Fazendo"
        tarefa_urgente['status'] = "Fazendo"
        salvar_dados(ARQUIVO_TAREFAS, tarefas)
        
        # Exibe detalhes da tarefa
        print(f"\n Tarefa de maior prioridade selecionada:")
        print(f"   ID: #{tarefa_urgente['id']}")
        print(f"   Título: {tarefa_urgente['titulo']}")
        print(f"   Descrição: {tarefa_urgente['descricao'] or 'N/A'}")
        print(f"   Prioridade: {tarefa_urgente['prioridade']}")
        print(f"   Origem: {tarefa_urgente['origem']}")
        print(f"   Status: FAZENDO")
        print(f"   Criada em: {formatar_data(tarefa_urgente['data_criacao'])}")
        
    except Exception as e:
        print(f" Erro ao verificar urgência: {e}")


def atualizar_prioridade():
    """
    Atualiza a prioridade de uma tarefa existente
    Propósito: Permitir alteração de prioridade conforme necessário
    Parâmetros: nenhum (entrada do usuário)
    Retorno: nenhum
    """
    print("\n[DEBUG] Executando a função atualizar_prioridade")
    print("=" * 50)
    print("🔄 ATUALIZAR PRIORIDADE")
    print("=" * 50)
    
    try:
        # Lista tarefas ativas
        tarefas_ativas = [t for t in tarefas if t['status'] not in ['Excluída', 'Arquivado']]
        
        if not tarefas_ativas:
            print("\n Não há tarefas ativas para atualizar.")
            return
        
        print("\nTarefas disponíveis:")
        for tarefa in tarefas_ativas:
            print(f"  ID #{tarefa['id']}: {tarefa['titulo']} (Prioridade: {tarefa['prioridade']})")
        
        # Solicita ID da tarefa
        id_input = input("\n→ Digite o ID da tarefa: ").strip()
        
        try:
            id_tarefa = int(id_input)
        except ValueError:
            print(" Erro: ID deve ser um número!")
            return
        
        # Busca a tarefa
        tarefa = buscar_tarefa_por_id(id_tarefa)
        
        if not tarefa:
            print(f" Erro: Tarefa #{id_tarefa} não encontrada!")
            return
        
        if tarefa['status'] in ['Excluída', 'Arquivado']:
            print(f" Erro: Não é possível atualizar tarefa com status '{tarefa['status']}'!")
            return
        
        # Solicita nova prioridade
        print("\nNovas prioridades disponíveis:")
        print("  1. Urgente")
        print("  2. Alta")
        print("  3. Média")
        print("  4. Baixa")
        
        opcao = input("→ Escolha a nova prioridade (1-4): ").strip()
        prioridades = {"1": "Urgente", "2": "Alta", "3": "Média", "4": "Baixa"}
        
        if opcao not in prioridades:
            print(" Erro: Opção inválida!")
            return
        
        nova_prioridade = prioridades[opcao]
        prioridade_antiga = tarefa['prioridade']
        
        # Atualiza a prioridade
        tarefa['prioridade'] = nova_prioridade
        salvar_dados(ARQUIVO_TAREFAS, tarefas)
        
        print(f"\n Prioridade atualizada com sucesso!")
        print(f"   Tarefa: {tarefa['titulo']}")
        print(f"   Prioridade anterior: {prioridade_antiga}")
        print(f"   Nova prioridade: {nova_prioridade}")
        
    except Exception as e:
        print(f" Erro ao atualizar prioridade: {e}")


def concluir_tarefa():
    """
    Marca uma tarefa como concluída
    Propósito: Finalizar tarefa e registrar data/hora de conclusão
    Parâmetros: nenhum (entrada do usuário)
    Retorno: nenhum
    """
    print("\n[DEBUG] Executando a função concluir_tarefa")
    print("=" * 50)
    print(" CONCLUIR TAREFA")
    print("=" * 50)
    
    try:
        # Lista tarefas em andamento
        tarefas_fazendo = [t for t in tarefas if t['status'] == 'Fazendo']
        
        if not tarefas_fazendo:
            print("\n Não há tarefas em andamento no momento.")
            return
        
        print("\nTarefas em andamento:")
        for tarefa in tarefas_fazendo:
            print(f"  ID #{tarefa['id']}: {tarefa['titulo']}")
        
        # Solicita ID da tarefa
        id_input = input("\n→ Digite o ID da tarefa a concluir: ").strip()
        
        try:
            id_tarefa = int(id_input)
        except ValueError:
            print(" Erro: ID deve ser um número!")
            return
        
        # Busca a tarefa
        tarefa = buscar_tarefa_por_id(id_tarefa)
        
        if not tarefa:
            print(f" Erro: Tarefa #{id_tarefa} não encontrada!")
            return
        
        if tarefa['status'] != 'Fazendo':
            print(f" Erro: A tarefa não está com status 'Fazendo'!")
            return
        
        # Atualiza status e data de conclusão
        tarefa['status'] = "Concluída"
        tarefa['data_conclusao'] = datetime.now().isoformat()
        salvar_dados(ARQUIVO_TAREFAS, tarefas)
        
        # Calcula tempo de execução
        tempo = calcular_tempo_execucao(tarefa['data_criacao'], tarefa['data_conclusao'])
        
        print(f"\n Tarefa concluída com sucesso!")
        print(f"   Tarefa: {tarefa['titulo']}")
        print(f"   Tempo de execução: {tempo}")
        print(f"   Concluída em: {formatar_data(tarefa['data_conclusao'])}")
        
    except Exception as e:
        print(f" Erro ao concluir tarefa: {e}")


def arquivar_tarefas_antigas():
    """
    Arquiva tarefas concluídas há mais de 7 dias
    Propósito: Mover tarefas antigas para arquivo de histórico
    Parâmetros: nenhum
    Retorno: nenhum
    """
    print("\n[DEBUG] Executando a função arquivar_tarefas_antigas")
    print("=" * 50)
    print(" ARQUIVAR TAREFAS ANTIGAS")
    print("=" * 50)
    
    try:
        # Data limite (7 dias atrás)
        data_limite = datetime.now() - timedelta(days=7)
        
        # Carrega tarefas arquivadas existentes
        tarefas_arquivadas = carregar_dados(ARQUIVO_ARQUIVADAS)
        
        tarefas_para_arquivar = []
        contador = 0
        
        # Identifica tarefas concluídas antigas
        for tarefa in tarefas:
            if tarefa['status'] == 'Concluída' and tarefa['data_conclusao']:
                try:
                    data_conclusao = datetime.fromisoformat(tarefa['data_conclusao'])
                    
                    if data_conclusao < data_limite:
                        tarefa['status'] = "Arquivado"
                        tarefas_para_arquivar.append(tarefa)
                        contador += 1
                        print(f"  → Arquivando: #{tarefa['id']} - {tarefa['titulo']}")
                        
                except Exception as e:
                    print(f"   Erro ao processar tarefa #{tarefa['id']}: {e}")
        
        if contador == 0:
            print("\n Não há tarefas antigas para arquivar.")
            return
        
        # Adiciona ao arquivo de arquivadas
        tarefas_arquivadas.extend(tarefas_para_arquivar)
        salvar_dados(ARQUIVO_ARQUIVADAS, tarefas_arquivadas)
        
        # Salva lista principal atualizada
        salvar_dados(ARQUIVO_TAREFAS, tarefas)
        
        print(f"\n {contador} tarefa(s) arquivada(s) com sucesso!")
        
    except Exception as e:
        print(f" Erro ao arquivar tarefas: {e}")


def excluir_tarefa():
    """
    Realiza exclusão lógica de uma tarefa
    Propósito: Marcar tarefa como excluída sem remover do banco
    Parâmetros: nenhum (entrada do usuário)
    Retorno: nenhum
    """
    print("\n[DEBUG] Executando a função excluir_tarefa")
    print("=" * 50)
    print(" EXCLUIR TAREFA")
    print("=" * 50)
    
    try:
        # Lista tarefas ativas
        tarefas_ativas = [t for t in tarefas if t['status'] != 'Excluída']
        
        if not tarefas_ativas:
            print("\n Não há tarefas disponíveis para excluir.")
            return
        
        print("\nTarefas disponíveis:")
        for tarefa in tarefas_ativas:
            print(f"  ID #{tarefa['id']}: {tarefa['titulo']} (Status: {tarefa['status']})")
        
        # Solicita ID da tarefa
        id_input = input("\n→ Digite o ID da tarefa a excluir: ").strip()
        
        try:
            id_tarefa = int(id_input)
        except ValueError:
            print(" Erro: ID deve ser um número!")
            return
        
        # Busca a tarefa
        tarefa = buscar_tarefa_por_id(id_tarefa)
        
        if not tarefa:
            print(f" Erro: Tarefa #{id_tarefa} não encontrada!")
            return
        
        if tarefa['status'] == 'Excluída':
            print(f" Erro: Tarefa já está excluída!")
            return
        
        # Confirmação
        confirmacao = input(f"\n Confirma exclusão da tarefa '{tarefa['titulo']}'? (s/n): ").strip().lower()
        
        if confirmacao != 's':
            print(" Operação cancelada.")
            return
        
        # Marca como excluída
        tarefa['status'] = "Excluída"
        salvar_dados(ARQUIVO_TAREFAS, tarefas)
        
        print(f"\n Tarefa excluída com sucesso!")
        print(f"   Tarefa: {tarefa['titulo']}")
        
    except Exception as e:
        print(f" Erro ao excluir tarefa: {e}")


def gerar_relatorio():
    """
    Gera relatório completo de todas as tarefas
    Propósito: Exibir visão geral do sistema com métricas
    Parâmetros: nenhum
    Retorno: nenhum
    """
    print("\n[DEBUG] Executando a função gerar_relatorio")
    print("=" * 50)
    print(" RELATÓRIO COMPLETO DE TAREFAS")
    print("=" * 50)
    
    try:
        if not tarefas:
            print("\n Não há tarefas cadastradas no sistema.")
            return
        
        # Separa tarefas por status
        pendentes = [t for t in tarefas if t['status'] == 'Pendente']
        fazendo = [t for t in tarefas if t['status'] == 'Fazendo']
        concluidas = [t for t in tarefas if t['status'] == 'Concluída']
        arquivadas = [t for t in tarefas if t['status'] == 'Arquivado']
        excluidas = [t for t in tarefas if t['status'] == 'Excluída']
        
        # Resumo geral
        print(f"\n RESUMO GERAL:")
        print(f"   Total de tarefas: {len(tarefas)}")
        print(f"   • Pendentes: {len(pendentes)}")
        print(f"   • Em andamento: {len(fazendo)}")
        print(f"   • Concluídas: {len(concluidas)}")
        print(f"   • Arquivadas: {len(arquivadas)}")
        print(f"   • Excluídas: {len(excluidas)}")
        
        # Tarefas pendentes
        if pendentes:
            print(f"\n TAREFAS PENDENTES ({len(pendentes)}):")
            for tarefa in pendentes:
                print(f"\n   ID #{tarefa['id']} - {tarefa['titulo']}")
                print(f"   Prioridade: {tarefa['prioridade']} | Origem: {tarefa['origem']}")
                print(f"   Criada em: {formatar_data(tarefa['data_criacao'])}")
        
        # Tarefas em andamento
        if fazendo:
            print(f"\n TAREFAS EM ANDAMENTO ({len(fazendo)}):")
            for tarefa in fazendo:
                print(f"\n   ID #{tarefa['id']} - {tarefa['titulo']}")
                print(f"   Prioridade: {tarefa['prioridade']} | Origem: {tarefa['origem']}")
                print(f"   Iniciada em: {formatar_data(tarefa['data_criacao'])}")
        
        # Tarefas concluídas
        if concluidas:
            print(f"\n TAREFAS CONCLUÍDAS ({len(concluidas)}):")
            for tarefa in concluidas:
                tempo = calcular_tempo_execucao(tarefa['data_criacao'], tarefa['data_conclusao'])
                print(f"\n   ID #{tarefa['id']} - {tarefa['titulo']}")
                print(f"   Prioridade: {tarefa['prioridade']}")
                print(f"   Tempo de execução: {tempo}")
                print(f"   Concluída em: {formatar_data(tarefa['data_conclusao'])}")
        
    except Exception as e:
        print(f" Erro ao gerar relatório: {e}")


def listar_arquivadas():
    """
    Lista todas as tarefas arquivadas
    Propósito: Exibir histórico de tarefas antigas
    Parâmetros: nenhum
    Retorno: nenhum
    """
    print("\n[DEBUG] Executando a função listar_arquivadas")
    print("=" * 50)
    print(" TAREFAS ARQUIVADAS")
    print("=" * 50)
    
    try:
        # Carrega tarefas arquivadas
        tarefas_arquivadas = carregar_dados(ARQUIVO_ARQUIVADAS)
        
        if not tarefas_arquivadas:
            print("\n Não há tarefas arquivadas no momento.")
            return
        
        print(f"\nTotal de tarefas arquivadas: {len(tarefas_arquivadas)}\n")
        
        for tarefa in tarefas_arquivadas:
            tempo = calcular_tempo_execucao(tarefa['data_criacao'], tarefa['data_conclusao'])
            print(f"ID #{tarefa['id']} - {tarefa['titulo']}")
            print(f"   Prioridade: {tarefa['prioridade']} | Origem: {tarefa['origem']}")
            print(f"   Tempo de execução: {tempo}")
            print(f"   Arquivada em: {formatar_data(tarefa['data_conclusao'])}")
            print()
        
    except Exception as e:
        print(f" Erro ao listar tarefas arquivadas: {e}")


# ==================== MENU PRINCIPAL ====================

def exibir_menu():
    """
    Exibe o menu principal do sistema
    Propósito: Mostrar opções disponíveis para o usuário
    Parâmetros: nenhum
    Retorno: nenhum
    """
    print("\n" + "=" * 50)
    print(" GERENCIADOR DE TAREFAS")
    print("=" * 50)
    print("1. Criar tarefa")
    print("2. Verificar urgência")
    print("3. Atualizar prioridade")
    print("4. Concluir tarefa")
    print("5. Excluir tarefa")
    print("6. Gerar relatório completo")
    print("7. Listar tarefas arquivadas")
    print("8. Arquivar tarefas antigas")
    print("9. Sair e salvar")
    print("=" * 50)


def executar_menu():
    """
    Executa o loop principal do menu
    Propósito: Gerenciar navegação e execução de funcionalidades
    Parâmetros: nenhum
    Retorno: nenhum
    """
    print("[DEBUG] Iniciando loop do menu principal")
    
    while True:
        exibir_menu()
        opcao = input("\n→ Escolha uma opção: ").strip()
        
        if opcao == "1":
            criar_tarefa()
        elif opcao == "2":
            verificar_urgencia()
        elif opcao == "3":
            atualizar_prioridade()
        elif opcao == "4":
            concluir_tarefa()
        elif opcao == "5":
            excluir_tarefa()
        elif opcao == "6":
            gerar_relatorio()
        elif opcao == "7":
            listar_arquivadas()
        elif opcao == "8":
            arquivar_tarefas_antigas()
        elif opcao == "9":
            print("\n Salvando dados...")
            salvar_dados(ARQUIVO_TAREFAS, tarefas)
            print(" Dados salvos com sucesso!")
            print(" Encerrando o sistema. Até logo!")
            exit()
        else:
            print(" Opção inválida! Tente novamente.")
        
        # Pausa para visualização
        input("\n Pressione ENTER para continuar...")


# ==================== INICIALIZAÇÃO DO SISTEMA ====================

def inicializar_sistema():
    """
    Inicializa o sistema carregando dados e verificando arquivos
    Propósito: Preparar ambiente para execução do sistema
    Parâmetros: nenhum
    Retorno: nenhum
    """
    global tarefas
    
    print("=" * 50)
    print(" INICIANDO SISTEMA DE GERENCIAMENTO DE TAREFAS")
    print("=" * 50)
    
    # Carrega dados existentes
    tarefas = carregar_dados(ARQUIVO_TAREFAS)
    
    # Garante que arquivo de arquivadas existe
    carregar_dados(ARQUIVO_ARQUIVADAS)
    
    print(" Sistema inicializado com sucesso!")
    print(f" {len(tarefas)} tarefa(s) carregada(s) do arquivo.")
    
    # Executa o menu principal
    executar_menu()


# ==================== EXECUÇÃO DO SISTEMA ====================

if __name__ == "__main__":
    inicializar_sistema()