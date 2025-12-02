import csv

def ler_dados(arquivo):
    """Lê o arquivo CSV e retorna lista de estudantes"""
    estudantes = []
    
    with open(arquivo, 'r', encoding='utf-8') as f:
        leitor = csv.DictReader(f, delimiter=';')
        
        for linha in leitor:
            try:
                linguagens = float(linha['linguagens_codigos_e_tecnologias'] or 0)
                matematica = float(linha['matematica_e_suas_tecnologias'] or 0)
                humanas = float(linha['ciencias_humanas_e_suas_tecnologias'] or 0)
                natureza = float(linha['ciencias_da_natureza_e_suas_tecnologias'] or 0)
                
                media = (linguagens + matematica + humanas + natureza) / 4
                
                estudante = {
                    'id': linha['id'],
                    'linguagens': linguagens,
                    'matematica': matematica,
                    'humanas': humanas,
                    'natureza': natureza,
                    'media': media,
                    'offer_id': linha['offer_id']
                }
                
                estudantes.append(estudante)
            except:
                continue
    
    return estudantes

def agrupar_por_oferta(estudantes):
    """Agrupa estudantes por offer_id"""
    ofertas = {}
    
    for estudante in estudantes:
        offer_id = estudante['offer_id']
        
        if offer_id not in ofertas:
            ofertas[offer_id] = []
        
        ofertas[offer_id].append(estudante)
    
    return ofertas

def classificar_estudantes(ofertas):
    """Classifica estudantes dentro de cada oferta"""
    
    for offer_id, estudantes in ofertas.items():
        # Filtra apenas estudantes com nota de linguagens > 0
        validos = [e for e in estudantes if e['linguagens'] > 0]
        
        # Ordena por nota de linguagens (do maior para o menor)
        validos.sort(key=lambda e: e['linguagens'], reverse=True)
        
        # Atribui a classificação
        for posicao, estudante in enumerate(validos, start=1):
            estudante['classificacao'] = posicao
        
        ofertas[offer_id] = validos
    
    return ofertas

def exibir_resultados(ofertas):
    """Mostra os resultados na tela"""
    
    print("\n" + "="*80)
    print("CLASSIFICAÇÃO DE ESTUDANTES POR OFERTA")
    print("="*80)
    
    # Estatísticas gerais
    total_ofertas = len(ofertas)
    total_estudantes = sum(len(est) for est in ofertas.values())
    
    print(f"\nTotal de Ofertas: {total_ofertas}")
    print(f"Total de Estudantes Classificados: {total_estudantes}")
    
    # Mostra as 5 primeiras ofertas como exemplo
    print("\n" + "-"*80)
    print("PRIMEIRAS 5 OFERTAS (exemplo):")
    print("-"*80)
    
    for idx, (offer_id, estudantes) in enumerate(list(ofertas.items())[:5], 1):
        print(f"\n Oferta {offer_id} - {len(estudantes)} estudantes")
        print(f"   {'Pos.':<6} {'ID':<10} {'Linguagens':<12} {'Média':<10}")
        print(f"   {'-'*40}")
        
        # Mostra os 5 primeiros de cada oferta
        for est in estudantes[:5]:
            print(f"   {est['classificacao']:<6} "
                  f"{est['id']:<10} "
                  f"{est['linguagens']:<12.2f} "
                  f"{est['media']:<10.2f}")
        
        if len(estudantes) > 5:
            print(f"   ... e mais {len(estudantes) - 5} estudantes")

def salvar_resultados(ofertas, arquivo_saida='resultados.csv'):
    """Salva os resultados em arquivo CSV"""
    
    with open(arquivo_saida, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f, delimiter=';')
        
        writer.writerow([
            'offer_id', 'classificacao', 'student_id', 
            'nota_linguagens', 'nota_matematica', 'nota_humanas', 
            'nota_natureza', 'media'
        ])
        
        for offer_id, estudantes in sorted(ofertas.items()):
            for est in estudantes:
                writer.writerow([
                    offer_id,
                    est['classificacao'],
                    est['id'],
                    f"{est['linguagens']:.2f}",
                    f"{est['matematica']:.2f}",
                    f"{est['humanas']:.2f}",
                    f"{est['natureza']:.2f}",
                    f"{est['media']:.2f}"
                ])
    
    print(f"\n Resultados salvos em: {arquivo_saida}")

def analisar_complexidade(ofertas, total_lidos):
    """Mostra a análise de complexidade do algoritmo"""
    
    print("\n" + "="*80)
    print("ANÁLISE DE COMPLEXIDADE")
    print("="*80)
    
    n = total_lidos
    k = len(ofertas)
    m_medio = sum(len(est) for est in ofertas.values()) / k if k > 0 else 0
    
    print(f"\nDados processados:")
    print(f"  • n (estudantes lidos): {n}")
    print(f"  • k (ofertas): {k}")
    print(f"  • m (média por oferta): {m_medio:.1f}")
    
    print(f"\nComplexidade por etapa:")
    print(f"  1. Leitura:        O(n) = O({n})")
    print(f"  2. Agrupamento:    O(n) = O({n})")
    print(f"  3. Ordenação:      O(k x m log m)")
    print(f"                     ≈ {k} x {m_medio:.0f} x log({m_medio:.0f})")
    
    import math
    if m_medio > 0:
        complexidade_sort = k * m_medio * math.log2(m_medio)
        print(f"                     ≈ {int(complexidade_sort)} operações")
    
    print(f"\n  Complexidade Total: O(n + k x m log m)")
    print(f"                      No pior caso: O(n log n)")
    
    print("\n" + "="*80)

def main():
    """Função principal que executa o algoritmo"""
    
    print("\n Iniciando classificação de estudantes...")
    
    print("\n Passo 1: Lendo arquivo CSV...")
    estudantes = ler_dados('CLASSIFICACAO DE DADOS.csv')
    print(f"   ✓ {len(estudantes)} estudantes lidos")
    
    print("\n Passo 2: Agrupando por oferta...")
    ofertas = agrupar_por_oferta(estudantes)
    print(f"   ✓ {len(ofertas)} ofertas encontradas")
    
    print("\n Passo 3: Classificando estudantes...")
    ofertas = classificar_estudantes(ofertas)
    total_classificados = sum(len(est) for est in ofertas.values())
    print(f"   ✓ {total_classificados} estudantes classificados")
    
    exibir_resultados(ofertas)
    
    print("\n Salvando resultados...")
    salvar_resultados(ofertas)
    
    analisar_complexidade(ofertas, len(estudantes))
    
    print("\n Processamento concluído!\n")

if __name__ == "__main__":
    main()