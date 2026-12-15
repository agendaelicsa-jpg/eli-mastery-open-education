# Eli Mastery Open Education

Iniciativa aberta da Eli Mastery Academy para ampliar o acesso a recursos de estudo, organização da aprendizagem e preparação para exames.

## Comece por aqui

- **Só tenho 15 minutos:** use o [roteiro para dias corridos](materiais/estudo-em-15-minutos.md), com checklist e exemplo preenchido.
- **Quero estudar hoje:** abra o [checklist de uma sessão](modelos/checklist-sessao.md). Escolha um tópico pequeno, escreva o que quer conseguir fazer e encerre anotando o próximo passo.
- **Quero montar uma rotina:** siga a [Trilha zero](materiais/trilha-zero-organizacao.md) em cinco sessões flexíveis. Se preferir ver como fica antes de preencher, comece pelo [exemplo fictício](materiais/exemplo-preenchido.md).
- **Quero praticar com cartões:** veja o [catálogo de atividades](CATALOG.md) ou siga as [instruções da interface local](app/README.md). A interface não pede conta; o progresso fica no navegador usado.
- **Quero consultar legislação:** abra o [Vade Mecum Aberto](https://agendaelicsa-jpg.github.io/vade-mecum-aberto/). O acervo mostra as fontes oficiais e o recorte revisado de cada norma. É gratuito e não exige conta.
- **Quero contribuir:** leia [como contribuir](docs/como-contribuir.md). Se encontrou uma instrução confusa, conte onde travou e proponha uma frase mais clara, sem incluir dados pessoais.

Os materiais em Markdown podem ser lidos direto no GitHub. Não é preciso instalar nada para usar o [kit gratuito](materiais/kit-inicial.md).

## Sobre o projeto

Este repositório reúne materiais, modelos e ideias educacionais que podem ser utilizados, adaptados e aprimorados pela comunidade. O projeto está em fase inicial e será construído gradualmente, com atenção à clareza, à responsabilidade e à acessibilidade.

A proposta é desenvolver uma base gratuita que ajude estudantes a:

- organizar uma rotina de estudos possível de manter;
- dividir conteúdos complexos em etapas menores;
- acompanhar revisão, prática e progresso;
- utilizar diferentes formas de explicação e exercício;
- preparar-se para exames com mais autonomia.

## Acessibilidade educacional

Uma frente importante do projeto é pesquisar e desenvolver estratégias de estudo mais acessíveis para pessoas autistas e para estudantes com TDAH/TDA. Isso inclui, entre outras possibilidades:

- instruções claras e previsíveis;
- tarefas divididas em passos menores;
- redução de sobrecarga cognitiva;
- rotinas flexíveis e adaptáveis;
- materiais com diferentes formas de apresentação;
- pausas, revisão espaçada e acompanhamento visual;
- alternativas para demonstrar compreensão.

Essas práticas não substituem avaliação ou acompanhamento profissional. O projeto busca oferecer recursos educacionais e não fazer diagnóstico ou tratamento.

## Princípios

1. **Acesso gradual:** começar com recursos simples, gratuitos e reutilizáveis.
2. **Privacidade:** não publicar dados de alunos, clientes, credenciais, tokens ou documentos confidenciais.
3. **Transparência:** indicar o que é material autoral, referência externa ou conteúdo ainda em revisão.
4. **Revisão humana:** ferramentas de inteligência artificial podem auxiliar a produção, mas todo material deve ser revisado antes da publicação.
5. **Respeito às diferenças:** acessibilidade deve ampliar escolhas, não impor um único modo de aprender.

## Estrutura planejada

- `docs/` — documentação pedagógica e decisões do projeto;
- `materiais/` — materiais educacionais gratuitos, quando publicados;
- `modelos/` — modelos de planejamento, revisão e acompanhamento;
- `acessibilidade/` — orientações e experiências sobre acessibilidade educacional;
- `CONTRIBUTING.md` — orientações para contribuições futuras.

A estrutura será ampliada conforme os primeiros materiais forem revisados. Nenhum arquivo da plataforma privada Eli Mastery Academy faz parte deste repositório.

## Materiais, formatos e documentação

O [primeiro kit gratuito](materiais/kit-inicial.md) já reúne um checklist de sessão, um modelo de revisão espaçada, um registro de dúvidas e um acompanhamento semanal. Os arquivos podem ser usados como texto, impressos ou adaptados para uma planilha.

A [Trilha zero: organizar o próprio estudo](materiais/trilha-zero-organizacao.md) apresenta um caminho inicial em cinco sessões flexíveis. O projeto também documenta [como testar os materiais](docs/como-testar.md) e mantém uma [política de privacidade](docs/privacidade.md) para orientar exemplos, feedback e contribuições.

O [exemplo preenchido](materiais/exemplo-preenchido.md) mostra uma situação fictícia do começo ao acompanhamento semanal. Os [critérios de qualidade](docs/criterios-de-qualidade.md) orientam a revisão de novos materiais antes da publicação.

A [trilha-piloto](materiais/trilha-piloto/01-definir-o-objetivo.md) ensina a definir objetivos, dividir tópicos, verificar a compreensão, praticar, ajustar e fechar um ciclo de estudo. Para exames específicos, o projeto seguirá o [processo de uso de edital oficial](docs/uso-de-edital.md), evitando inventar ou desatualizar requisitos. Novos visitantes podem consultar a [FAQ](docs/faq.md).

Quem quiser participar pode consultar [como contribuir](docs/como-contribuir.md). O GitHub também oferece modelos de issue para sugestão de material, feedback de acessibilidade e relato de problema.

Os futuros materiais seguirão uma [arquitetura de níveis](docs/arquitetura-de-niveis.md), do Inicial ao Desafio e transferência. A [ficha de material](modelos/ficha-de-material.md) ajudará a registrar objetivo, apoio, verificação, adaptação de dificuldade, fontes e revisão de acessibilidade.

A [demonstração dos cinco níveis](materiais/demonstracao-cinco-niveis.md) aplica essa arquitetura a um tema fictício. A [rubrica de progressão](modelos/rubrica-progressao.md) ajuda a escolher o próximo desafio sem transformar o nível em um rótulo pessoal.

Para permitir expansão futura, o projeto também possui um [formato JSON](especificacao/material.schema.json), um [validador sem dependências externas](scripts/validate_materials.py) e um [pipeline de conteúdo](docs/pipeline-de-conteudo.md). O [catálogo](CATALOG.md) é gerado automaticamente, e os cartões podem ser exportados para [CSV](flashcards.csv) e usados em uma planilha. O GitHub Actions valida automaticamente os materiais estruturados alterados.

O projeto inclui uma demonstração estruturada nos cinco níveis, testes automatizados e instruções de [desenvolvimento](docs/desenvolvimento.md). A automação verifica tanto a estrutura dos materiais quanto a geração do catálogo, do índice da interface e dos cartões.

Também existe uma [interface local de estudo](app/README.md), sem login, servidor de aplicação ou coleta de dados. Ela lê os materiais JSON, filtra por nível, exibe atividades e revisa cartões usando apenas o armazenamento local do navegador.

Para acompanhar e reutilizar o projeto, consulte o [histórico de mudanças](CHANGELOG.md) e os [metadados de citação](CITATION.cff).

O [status atual](STATUS.md) mostra o que já foi concluído e o que ainda falta para um primeiro lançamento mais forte. O projeto também possui [política de segurança](SECURITY.md) e [código de conduta](CODE_OF_CONDUCT.md).

## Status

A versão pública já oferece modelos de estudo, trilhas, atividades estruturadas e uma interface local. É um projeto em fase inicial, separado da plataforma privada, e ainda não tem métricas consolidadas de uso ou de contribuições externas.

## Como contribuir

Sugestões podem ser enviadas por issues com linguagem respeitosa e informações suficientes para reprodução ou análise. Antes de enviar uma contribuição, não inclua dados pessoais, credenciais, chaves de API, informações de alunos ou conteúdo protegido de terceiros.

## Licença

O conteúdo deste repositório é disponibilizado sob a licença MIT, salvo indicação diferente em um arquivo ou pasta específica.
