"""Lista de temas, na ordem da trilha. ⟦português‖inglês⟧ marca os textos nos dois idiomas."""
CATEGORIAS = {
    'dados': '⟦Dados‖Data⟧',
    'arq': '⟦Arquitetura‖Architecture⟧',
    'conf': '⟦Confiabilidade‖Reliability⟧',
    'api': '⟦APIs e segurança‖APIs and security⟧',
}
# (página em português, página em inglês, categoria, título, resumo)
TEMAS = [
    ('banco', 'database', 'dados', '⟦Como escalar um banco de dados‖How to scale a database⟧',
     '⟦Índices, cache, read replicas e shards: o que cada um resolve e em que ordem tentar.‖Indexes, cache, read replicas and shards: what each one solves and which to try first.⟧'),
    ('transacoes', 'transactions', 'dados', '⟦Transações: duas compras, um item só‖Transactions: two purchases, one item⟧',
     '⟦O que acontece quando duas pessoas mexem no mesmo dado, e como o banco evita a confusão.‖What happens when two people touch the same data, and how the database avoids the mess.⟧'),
    ('cqrs', 'cqrs', 'arq', '⟦CQRS: um modelo para gravar, outro para ler‖CQRS: one model to write, another to read⟧',
     '⟦Quando separar escrita e leitura, como manter as duas em sincronia e por que nem sempre vale a pena.‖When to separate writes from reads, how to keep the two in sync, and why it isn’t always worth it.⟧'),
    ('mensageria', 'messaging', 'arq', '⟦Mensageria: deixe o recado e siga em frente‖Messaging: leave a message and move on⟧',
     '⟦Filas, tópicos, partições e o que fazer quando uma mensagem se perde ou chega duas vezes.‖Queues, topics, partitions, and what to do when a message is lost or arrives twice.⟧'),
    ('sagas', 'sagas', 'arq', '⟦Sagas: desfazer quando não dá para voltar no tempo‖Sagas: undoing when you can’t go back in time⟧',
     '⟦Como concluir, ou cancelar por inteiro, uma compra que passa por vários serviços.‖How to complete, or fully cancel, a purchase that goes through several services.⟧'),
    ('resiliencia', 'resilience', 'conf', '⟦Retry, timeout e circuit breaker‖Retry, timeout and circuit breaker⟧',
     '⟦Como impedir que um serviço fora do ar derrube todos os outros.‖How to stop one service that is down from taking all the others with it.⟧'),
    ('observabilidade', 'observability', 'conf', '⟦Observabilidade, traces e OpenTelemetry‖Observability, traces and OpenTelemetry⟧',
     '⟦Como descobrir qual serviço deixou a compra lenta e configurar isso na prática.‖How to find out which service made a purchase slow, and how to set that up in practice.⟧'),
    ('estilos-de-api', 'api-styles', 'api', '⟦REST, gRPC e GraphQL: três jeitos de pedir dados‖REST, gRPC and GraphQL: three ways to ask for data⟧',
     '⟦O mesmo pedido nos três estilos, o que cada um ganha, o que cada um paga e quando usar.‖The same request in all three styles, what each one gains, what each one costs and when to use it.⟧'),
    ('idempotencia', 'idempotency', 'api', '⟦Idempotência: repetir sem cobrar duas vezes‖Idempotency: repeating without charging twice⟧',
     '⟦O que fazer quando a resposta se perde e ninguém sabe se a operação aconteceu.‖What to do when a response is lost and nobody knows whether the operation happened.⟧'),
    ('rate-limiting', 'rate-limiting', 'api', '⟦Rate limiting: quanto cada um pode pedir‖Rate limiting: how much each one can ask for⟧',
     '⟦Como impedir que um cliente apressado deixe todos os outros sem atendimento.‖How to stop one client in a hurry from leaving everyone else without service.⟧'),
    ('oauth', 'oauth', 'api', '⟦OAuth e JWT: dar acesso sem entregar a senha‖OAuth and JWT: giving access without handing over the password⟧',
     '⟦O que viaja em cada passo do login, o que há dentro de um token e o que a API precisa conferir.‖What travels in each step of a login, what is inside a token, and what the API has to check.⟧'),
]
