"""

dag_id = Um identificador único para a DAG no cluster;

description = Descrição da DAG;

schedule = INtervalo de tempo no qual a DAG será executada;

start_date = Data e hora em que a DAG deve começar a ser executada;

end_date = Data e hora em que a DAG não deve começar a ser executada;

catchup = Determina se a DAG deve executar todas as tarefas que deveriam ter sido executadas desde a data de start_date até o momento atual. Padrão é true;

default_view = Visualização padrão da interface Airflow para esta DAG. Por exemplo, "grid";

max_active_runs = Máximo de execuções ativas da DAG permitidas;

Max_active_tasks = Limita o número máxio de tasks ativas;

tags = Lista de tags para marcar a DAG (muito usado para identificaçã / filtro);

default_args = Dicionário de argumentos padrão que serão aplicados a todas as tarefas da DAG, a menos que sejam especificamente substituídos;



#############

SCHEDULE

@once: Executa uma vez.
@hourly: No início de cada hora.
@daily: Meia-noite de cada dia.
@weekly: Domingos à meia-noite.
@monthly: Meia-noite do primeiro dia do mês.


minuto hora dia_do_mes mes dia_da_semana

0 0 * * 1       = 00:00 de segunda feira
0 20 5 * *      = 20:00 do dia 5 do mês
30 6 * * *      = 06:30 todos os dias
0 20 * * 1      = 20:00 toda segunda feira
0 9-18 * * 1-5  = as horas de 9 a 18, de segunda a sexta
*/15 * * * *    = a cada 15 minutos

https://crontab.guru/

#############


"""


