import os
from ortools.sat.python import cp_model

def extrair_instancia(arquivo_txt, nome_instancia="instance car1"):
    with open(arquivo_txt, 'r') as f:
        linhas = f.readlines()
        
    inicio_idx = -1
    for i, linha in enumerate(linhas):
        if nome_instancia in linha:
            # Procura a próxima linha que tenha exatamente as dimensões (Jobs Máquinas)
            for j in range(i + 1, len(linhas)):
                partes = linhas[j].strip().split()
                if len(partes) == 2 and partes[0].isdigit() and partes[1].isdigit():
                    inicio_idx = j
                    break
            break
            
    if inicio_idx == -1:
        return None, None, None

    num_jobs = int(linhas[inicio_idx].strip().split()[0])
    num_machines = int(linhas[inicio_idx].strip().split()[1])
    
    jobs_data = []
    for i in range(num_jobs):
        dados = list(map(int, linhas[inicio_idx + 1 + i].strip().split()))
        job = []
        for j in range(0, len(dados), 2):
            machine_id = dados[j]
            processing_time = dados[j+1]
            job.append((machine_id, processing_time))
        jobs_data.append(job)
        
    return num_jobs, num_machines, jobs_data

def resolver_flowshop_ortools(num_jobs, num_machines, jobs_data):
    print("\n--- Iniciando Otimização com Google OR-Tools (CP-SAT) ---")
    model = cp_model.CpModel()
    
    # Horizonte máximo de tempo (soma de todos os tempos de todas as tarefas)
    horizon = sum(task[1] for job in jobs_data for task in job)
    
    all_tasks = {}
    machine_to_intervals = {m: [] for m in range(num_machines)}
    
    # Criar variáveis de intervalo para cada operação
    for job_id, job in enumerate(jobs_data):
        for task_id, task in enumerate(job):
            machine = task[0]
            duration = task[1]
            suffix = f'_j{job_id}_t{task_id}'
            start_var = model.NewIntVar(0, horizon, 'start' + suffix)
            end_var = model.NewIntVar(0, horizon, 'end' + suffix)
            interval_var = model.NewIntervalVar(start_var, duration, end_var, 'interval' + suffix)
            all_tasks[job_id, task_id] = {'start': start_var, 'end': end_var, 'interval': interval_var}
            machine_to_intervals[machine].append(interval_var)
            
    # Restrição 1: Uma máquina processa apenas uma tarefa por vez (Não sobreposição)
    for machine in range(num_machines):
        model.AddNoOverlap(machine_to_intervals[machine])
        
    # Restrição 2: Precedência dentro do mesmo Job (A tarefa 2 só começa após o fim da 1)
    for job_id, job in enumerate(jobs_data):
        for task_id in range(len(job) - 1):
            model.Add(all_tasks[job_id, task_id + 1]['start'] >= all_tasks[job_id, task_id]['end'])
            
    # Função Objetivo: Minimizar o Makespan (fim da última tarefa do último job a terminar)
    makespan = model.NewIntVar(0, horizon, 'makespan')
    model.AddMaxEquality(makespan, [all_tasks[job_id, len(job) - 1]['end'] for job_id, job in enumerate(jobs_data)])
    model.Minimize(makespan)
    
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = 15.0 # Limite de tempo
    
    print("Resolvendo...")
    status = solver.Solve(model)
    
    if status == cp_model.OPTIMAL or status == cp_model.FEASIBLE:
        print(f"[SUCESSO] Melhor Makespan encontrado: {solver.ObjectiveValue()}")
        if status == cp_model.OPTIMAL:
            print("Status: ÓTIMO COMPROVADO")
        else:
            print("Status: Solução viável (limite de tempo atingido)")
    else:
        print("[ERRO] Nenhuma solução encontrada.")

if __name__ == "__main__":
    caminho = os.path.join("instancias_flowshop", "flowshop1.txt")
    if os.path.exists(caminho):
        print("Lendo instâncias...")
        n_jobs, n_mach, jobs_data = extrair_instancia(caminho, "instance car1")
        if jobs_data:
            print(f"Instância 'car1' carregada: {n_jobs} Jobs, {n_mach} Máquinas.")
            resolver_flowshop_ortools(n_jobs, n_mach, jobs_data)
        else:
            print("Não foi possível ler os dados da instância no arquivo.")
    else:
        print(f"[AVISO] O arquivo {caminho} não existe. Execute 'uv run main.py' primeiro.")