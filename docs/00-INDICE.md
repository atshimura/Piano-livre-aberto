- [Release 0.9.63 — Integração das Implementações 1–4](releases/0.9.63-open-beta.md)
- [120 — Implementação 4: OSMD único, execução técnica, diagnóstico local e revisão da suíte](120-IMPLEMENTACAO-4-EXECUCAO-OSMD-TESTES-IMPACTO-SUITE.md)
- [119 — Implementação 4: OSMD único, compatibilidade integral Criação → Biblioteca → Estudar, erros locais e remoção de motores antigos](119-IMPLEMENTACAO-4-OSMD-UNICO-COMPATIBILIDADE-CRIACAO-ESTUDAR.md)
- [118 — Implementação 3: execução, controles, preservação de dados e revisão da suíte completa](118-IMPLEMENTACAO-3-EXECUCAO-TESTES.md)
- [117 — Implementação 3: interpretação por ataques, regularização rítmica e Uniformizar trecho (planejamento aprovado)](117-IMPLEMENTACAO-3-INTERPRETACAO-RITMICA-UNIFORMIZAR-TRECHO.md)
- [116 — Implementação 2: excluir partitura gerada sem apagar composição MIDI; auditoria da suíte](116-IMPLEMENTACAO-2-EXCLUIR-PARTITURA-CRIACAO.md)
- [115 — Implementação 1: auditoria e correções da suíte completa (sem executá-la)](115-IMPLEMENTACAO-1-AUDITORIA-SUITE.md)
- [114 — Exclusão segura de músicas na Biblioteca (implementação técnica, sem APK)](114-BIBLIOTECA-EXCLUSAO-MUSICAS.md)

- [Release 0.9.64 — Correção de acesso às configurações da partitura](releases/0.9.64-open-beta.md)

# Documentação do Piano Livre aberto

## Linha ZAi — reinício do gerador (08/11/2026)

- [ZAI-016 — Entrega: diagnóstico de gravação MIDI e APK principal 0.9.77](ZAI-016-ENTREGA-DIAGNOSTICO-MIDI-APK-20261213.md): 20 checks de correção, teste Android de gravação/salvamento/exportação, build principal 0.9.77 assinado e hash remoto.
- [ZAI-016 — Plano do diagnóstico de gravação MIDI](ZAI-016-DIAGNOSTICO-GRAVACAO-MIDI-20261213.md): cronômetro versus eventos MIDI, salvamento/revisão, fontes de falha e critérios de aceitação.

- [ZAI-015 — Entrega: modo Aprender, lições de leitura musical, MIDI e APK principal 0.9.76](ZAI-015-ENTREGA-APK-PRINCIPAL-20261112.md): PRs #158/#159/#160, 138 verificações JVM, 78 contratos, GUI Android, assinatura permanente, hash e download direto.
- [ZAI-015 — Plano: Escolher e tocar e Ler partitura](ZAI-015-APRENDER-TELAS-MOTOR-MIDI-20261112.md): quatro telas aprovadas, progressão pedagógica, catálogo, reconhecimento USB-MIDI/virtual e dados locais por perfil.

- [ZAI-014 — Entrega: barra única na prévia, partitura ampliada e APK 0.9.75](ZAI-014-ENTREGA-APK-PRINCIPAL-20261111.md): PR #154, testes de OSMD e Android GUI, assinatura permanente, SHA-256 e download.
- [ZAI-014 — Plano aprovado da barra única superior](ZAI-014-PREVIA-BARRA-UNICA-20261111.md): Voltar, composição, BPM, zoom, informações MIDI e Salvar/Biblioteca sem rodapé.

- [ZAI-013 — Entrega: prévia com zoom junto ao BPM e última pauta desobstruída, APK 0.9.74](ZAI-013-ENTREGA-APK-PRINCIPAL-20261111.md): PR #150, testes em navegador OSMD e GUI Android, assinatura pública permanente, SHA-256 e download GitHub.
- [ZAI-013 — Planejamento: barra superior de zoom e segurança da última pauta](ZAI-013-PREVIA-PAUTA-FINAL-ZOOM-TOPO-20261111.md): layout aprovado, diagnóstico de sobreposição, comportamento de zoom/rolagem e critérios de teste.

- [ZAI-012 — Entrega: correção da rolagem no Laboratório e APK principal 0.9.73](ZAI-012-ENTREGA-APK-PRINCIPAL-20261111.md): 12 checks CI, GUI Android em três dispositivos simulados, SHA-256 e download assinado.
- [ZAI-012 — Diagnóstico e correção com medição do viewport real](ZAI-012-CORRECAO-ROLAGEM-SELETOR-20261111.md): captura da regressão, foco/offset, dimensões do ScrollView e teste visual em emulador.

- [ZAI-011 — Entrega: telas adaptativas do Laboratório e Criação, APK 0.9.72](ZAI-011-ENTREGA-ALTURA-RESPONSIVA-APK-20261111.md): PR #142, 89 verificações JVM de altura, CI Android, assinatura permanente e SHA-256 do APK publicado.
- [ZAI-011 — Diagnóstico e contrato da adaptação vertical](ZAI-011-TELAS-LABORATORIO-CRIACAO-ALTURA-ADAPTATIVA.md): cartões por viewport, cabeçalho fixo, colunas com scroll independente e acessibilidade.

- [ZAI-010 — Entrega: Laboratório em três modos, Criação contextual, figuras sem pontos e APK principal 0.9.71](ZAI-010-ENTREGA-APK-PRINCIPAL-20261111.md): PR #138 integrado à zai/lab, 1.178 verificações JVM, build e assinatura permanente, SHA-256 e download GitHub verificado.
- [ZAI-010 — Planejamento e contrato das telas e das figuras simples](ZAI-010-LABORATORIO-CRIACAO-PAINEL-FIGURAS.md): três modos, painel de duas colunas, revisão e biblioteca contextual, MusicXML sem pontos nas notas e MIDI original íntegro.

- [ZAI-009 — Entrega: transcrição de notas/durações sem pausas visíveis, APK 0.9.70](ZAI-009-ENTREGA-APK-PRINCIPAL-20261110.md): 1.124 checks JVM, Chromium OSMD com 24 notas/16 pausas ocultas, assinatura permanente, hash e download raw.

- [ZAI-009 — Transcrição básica de notas e durações, sem pausas e articulações visíveis](ZAI-009-NOTAS-DURACOES-SEM-SIMBOLOS.md): alturas, ataques, ritmo e acordes; pausas temporais não imprimíveis, S1, OSMD Chromium real e regressões, APK principal 0.9.70.

- [ZAI-008 — Entrega da escrita de pausas e layout responsivo, APK 0.9.69](ZAI-008-ENTREGA-APK-PRINCIPAL-20261110.md): JVM 1.065 verificações, Chromium OSMD 360/800/1100 px, certificado permanente, SHA-256 e download GitHub direto.

- [ZAI-008 — Pausas legíveis e quebra automática de linhas na Criação](ZAI-008-PAUSAS-LEGIVEIS-PARTITURA-RESPONSIVA.md): minimização conservadora de pausas, MusicXML/OSMD responsivo sem rolagem horizontal e testes em Chromium 360/800/1100 px.

- [ZAI-007 — Planejamento da partitura simplificada sem ligaduras](ZAI-007-PARTITURA-SIMPLIFICADA-SEM-LIGADURAS.md): uma figura por Note On, MIDI original intacto, regeneração explícita de derivados antigos e edição manual futura.
- [ZAI-007 — Entrega do APK principal 0.9.68](ZAI-007-ENTREGA-APK-PRINCIPAL-20261110.md): 355 verificações JVM, assinatura permanente, SHA-256 e download direto no GitHub sem Library.

- [ZAI-006 — Entrega, evidências e APK 0.9.67 no GitHub](ZAI-006-ENTREGA-APK-PRINCIPAL-20261110.md): 314 verificações JVM, pacote principal, assinatura permanente, SHA-256 e link direto sem Library.

- [ZAI-006 — Durações, S1 real e nenhuma ligadura de expressão automática](ZAI-006-DURACOES-S1-SEM-LIGADURA-EXPRESSAO.md): planejamento, testes com 22 ataques e nota sustentada por cinco minutos, preservação de pausas e APK principal.

- [ZAI-005 — Downloads diretos de APKs no GitHub, sem Library](ZAI-005-DISTRIBUICAO-APK-GITHUB-DIRETO.md): contrato de distribuição permanente via `zai/downloads`, SHA-256, metadados, links estáveis e cuidados de instalação.

- [ZAI-004 — Entrega e APK principal assinado 0.9.66](ZAI-004-ENTREGA-APK-PRINCIPAL-20261110.md): execução CI, 266 verificações JVM, SHA-256, certificado permanente, compatibilidade e testes físicos pendentes.

- [ZAI-004 — Coesão dos acordes MIDI e grafia de alturas](ZAI-004-ACORDES-COESAO-ALTURAS-APK-PRINCIPAL.md): caso real C/Cm, causas, critérios, regressões e APK principal 0.9.66.

- [ZAI-003 — APK principal 0.9.65 assinado, versão 74](ZAI-003-APK-ATUALIZACAO-PRINCIPAL-20261109.md): aprovação do mantenedor, CI, hash, assinatura, instalação sobre a beta 0.9.64 e limites de compatibilidade.

- [ZAI-002 — Relatório de entrega do APK isolado e testes aprovados](ZAI-002-ENTREGA-APK-ISOLADO-20261109.md): CI, SHA-256, 14 notas reais, limitações físicas e identidade Android separada.

- [ZAI-002 — Correção do ritmo e da articulação com MIDI real + APK ZAi isolado](ZAI-002-CORRECAO-RITMO-ARTICULACAO-APK-ISOLADO.md): contrato, 14 notas reais, estacato, legato, sobreposição, ligaduras e pacote exclusivo.

- [ZAI-001 P5 — Integração e APK de teste assinado, GitHub Actions SUCCESS](ZAI-001-P5-INTEGRACAO-APK-TESTE.md): PRs #111/#112, run #42536602439, SHA-256 e ressalvas de testes físicos.

- [ZAI-001 — Gerador de partitura simples, duas pautas e reconhecimento automático de semínimas/mínimas](ZAI-001-REINICIO-GERADOR-PARTITURAS.md). **Plano aprovado na linha ZAi; ainda sem implementação ou testes.** Substitui apenas na ZAi as regras históricas C2 de ajustes e heurísticas, preservando a gravação MIDI original e o OSMD. Protocolo em [ZAI-CONTINUIDADE](../ZAI-CONTINUIDADE.md).

## Ajustes da candidata 0.9.62 — seis alterações aprovadas

- [107 — Botões iguais de Biblioteca/Laboratório no banner e Histórico/Como usar nas configurações](107-HOME-BANNER-ATALHOS.md). Alteração 1.
- [108 — Cabeçalho da Biblioteca: Coleções, Importar e Busca iguais e responsivos, sem Categoria](108-CABECALHO-BIBLIOTECA-MINIMALISTA.md). Alteração 2.
- [109 — Estudar: cabeçalho e controles verticais compactos, informações da música em uma linha](109-ESTUDAR-CONTROLES-COMPACTOS.md). Alteração 3.
- [110 — Estudar: barras superiores permanentemente visíveis](110-ESTUDAR-BARRAS-SEMPRE-VISIVEIS.md). Alteração 4.
- [111 — Criação: agrupamento responsivo de botões e campos, blocos A/B/C](111-CRIACAO-REFORMA-RESPONSIVA-ABC.md). Alteração 5.
- [112 — Criação: adicionar partitura gerada à Biblioteca e estudar pelo fluxo comum](112-CRIACAO-ADICIONAR-A-BIBLIOTECA.md). Alteração 6.
- [113 — Atualização dos testes completos após seis mudanças](113-ATUALIZACAO-SUITE-SEIS-MUDANCAS.md). CI e fixtures ajustados.
- [0.9.62-open-beta — Seis alterações, suíte integral e publicação autorizada](releases/0.9.62-open-beta.md). Só será considerada publicada após checks completos e comprovação da Release.

## Auditoria da suíte 0.9.61

- [106 — Revisão integral dos testes, atualização Home/Estudar, release e preservação de dados](106-AUDITORIA-SUITE-0961.md).

## Release candidata 0.9.61

- [0.9.61-open-beta — Criação C2 completa, testes, assinatura e publicação](releases/0.9.61-open-beta.md). Publicação autorizada, condicionada à integração protegida na main e checks completos do commit de distribuição; nenhuma Release será declarada antes da existência efetiva no GitHub.


## Criação C2 — Implementações técnicas

- [101 — Contrato original de Criação C2](101-CRIACAO-C2-PLANO-EXECUCAO.md)
- [102 — Motor MIDI → MusicXML (C2-A)](102-CRIACAO-C2-A-MOTOR-IMPLEMENTACAO.md)
- [103 — Prévia e ajustes musicais e de pautas (C2-B)](103-CRIACAO-C2-B-PREVIA-AJUSTES.md)
- [104 — Salvamento atômico, backup v4 e Estudar (C2-C)](104-CRIACAO-C2-C-PERSISTENCIA-BACKUP-ESTUDAR.md)
- [105 — Corpus, regressão dirigida e evidências (C2-D)](105-CRIACAO-C2-D-VALIDACAO-ENTREGA.md)

**Estado:** implementações versionadas em branches técnicas; a `main` e APKs públicos não contêm C2 enquanto a integração protegida estiver pendente. A C2-C está integrada à branch técnica C2-A/B (PR #98); a C2-D está implementada em branch de validação, ainda sem merge para main.


## Correção de inicialização 0.9.60

- [Release candidata 0.9.60 — abertura sempre na Tela Inicial](releases/0.9.60-open-beta.md): diagnóstico e correção do redirecionamento indevido ao Estudar, testes de reabertura sem apagar sessão e autorização de publicação versionada. [Issue #92](https://github.com/atshimura/Piano-livre-aberto/issues/92).

## Implementação E — Descobrir (candidata 0.9.59, E-D em validação)

- [95 — Implementação E: ampliação da pauta, notas no início e enquadramento automático reversível](95-IMPLEMENTACAO-E-DESCOBRIR-PAUTA.md): três decisões aprovadas, diagnóstico dos arquivos, sequência E0–E6, ensaios extremos simultâneos, aceite, riscos e retomada. **Somente documentação; nenhuma funcionalidade E foi implementada nesta entrega.** [Issue #89](https://github.com/atshimura/Piano-livre-aberto/issues/89).
- [96 — Implementação E: quatro blocos de execução solicitáveis](96-IMPLEMENTACAO-E-QUATRO-BLOCOS.md): **E-A Diagnóstico Direto**, **E-B Pauta Grande e Alinhada**, **E-C Escala Inteligente Reversível**, **E-D Validação e Entrega**. Meta 8–12 h de esforço; define os comandos de retomada, dependências e critérios de saída. **E-A/E-B/E-C implementados na branch #91; E-D em validação final.** [Registro E-D](100-IMPLEMENTACAO-E-E-D-VALIDACAO-ENTREGA.md) · [Candidata 0.9.59](releases/0.9.59-open-beta.md). [Relatório E-C](99-IMPLEMENTACAO-E-E-C-ENQUADRAMENTO-REVERSIVEL.md). [Evidências E-A](97-IMPLEMENTACAO-E-E-A-BASELINE.md) · [Relatório E-B](98-IMPLEMENTACAO-E-E-B-PAUTA-ALINHADA.md) · [PR #91](https://github.com/atshimura/Piano-livre-aberto/pull/91).

Criação C1 (C1.1–C1.5) implementada na branch `feat/criacao-c1`, baseada na main `cf4b24b` (0.9.54/63), candidata 0.9.55/64. PR #82 aberto para revisão; build #752 e emulador completo #729 passaram no SHA `a86ea4d6d57e8cfb3dc834d03ee989ef742a022d`. Sem merge/Release; publicação exige autorização. Testes físicos Yamaha P-45/Realme 7 5G/Lenovo Tab M9 continuam pendentes.


- [74 — Ajustes da Tela Inicial após a beta 0.9.52](74-AJUSTES-TELA-INICIAL-POS-BETA-0952.md): banner 30% menor, três atalhos ampliados, biblioteca reorganizada e grade de duas colunas; entrega em PR, sem merge/Release.

## Criação C1 — implementação concluída, integração pendente

- [76 — Criação C1: escopo-base, navegação, gravação, projetos e continuidade](76-CRIACAO-C1-ESCOPO-E-CONTINUIDADE.md): especificação integral do Laboratório Musical → Criação, uma tomada MIDI, reprodução via instrumento, lista de projetos, busca, ordenação, Lixeira, perfis, recuperação, exportação .mid e backup.
- [78 — Implementação C1, limites, backup e pendências de validação](78-CREACAO-C1-IMPLEMENTACAO.md).
- [Prompt de retomada e implementação da Criação C1](prompts/CRIACAO_C1_IMPLEMENTACAO.md): guia executável para a frase “vamos continuar a implementação do criação - C1”; [issue #79](https://github.com/atshimura/Piano-livre-aberto/issues/79). Implementação funcional e validada por CI; confira o [registro técnico e estado de validação](78-CREACAO-C1-IMPLEMENTACAO.md).

- [73 — Consolidação, integração e publicação, Prompt 4](73-CONSOLIDACAO-PUBLICACAO-PROMPT-04.md): precedência sobre os estados históricos de PR aberto abaixo; versão 0.9.52, gates finais, assinatura, APK e aceite físico pendente.
- [Notas da 0.9.52-open-beta](releases/0.9.52-open-beta.md).

**Esta documentação trata do repositório público.** O código provém de um desenvolvimento prévio privado, mas não depende do histórico ou de arquivos restritos para compilar.

## Entregas em preparação
- [72 — Consolidação MIDI e interfaces, Prompt 3](72-CONSOLIDACAO-MIDI-INTERFACES-PROMPT-03.md): estado compartilhado, reconexão, encerramento de notas, lifecycle e provas sintéticas nas duas telas; branch dependente do Prompt 2, sem merge/Release.
- [71 — Tela Estudar, Prompt 2](71-TELA-ESTUDAR-PROMPT-02.md): cabeçalho unificado, renderização automática, ocultação/restauração, medições e evidências no PR #73, dependente do PR #71; sem merge ou Release e com aceite físico pendente.
- [70 — Tela inicial, Prompt 1](70-TELA-INICIAL-PROMPT-01.md): implementação técnica concluída, evidências e APK verificados; PR #71 aberto para integração posterior, sem Release desta entrega e com aceite físico pendente. Próxima etapa: Prompt 2 — Tela Estudar.
- [66 — Laboratório Descobrir 1.0](66-LABORATORIO-DESCOBRIR-1.0.md): interface mínima pública, reconhecimento USB-MIDI, pauta nativa, testes e pendências de aceite.

## Documentos vigentes
- [65 — Auditoria e reconciliação da Entrega B](65-ENTREGA-B-AUDITORIA-E-RECONCILIACAO.md): falha da jornada Android, reconciliação de PRs e estado da prova B1+B.
- [01 — Visão e requisitos](01-VISAO-E-REQUISITOS.md): decisões de produto e critérios para V1.
- [02 — Arquitetura](02-ARQUITETURA.md): Android, MIDI, MusicXML e renderização.
- [03 — Notação e tempo](03-NOTACAO-TEMPO.md): renderizador, rolagem, claves e representação.
- [04 — MIDI e aprendizagem](04-MIDI-ESTUDO.md): regras pedagógicas e MIDI.
- [05 — Dados e backup](05-DADOS-BACKUP.md): perfis, sessões e persistência.
- [06 — Compilação e testes](06-BUILD-TESTES.md): fluxos públicos verificáveis.
- [07 — Estado e roadmap](07-ESTADO-E-ROADMAP.md): entregue versus pendente.
- [08 — Decisões](08-DECISOES.md): histórico funcional (ler à luz do AGENTS atual).
- [09 — Segurança e licenças](09-SEGURANCA-LICENCAS.md): prevenção e restrições.
- [10 — Continuidade](10-CONTINUIDADE.md): instruções para desenvolvedor/IA.
- [11 — Manual de teste](11-MANUAL-DE-USO-BETA.md): uso do APK público.
- [Assinatura pública](ASSINATURA.md): criação local e GitHub Secrets.
- [Licenças das partituras](LICENCAS-PARTITURAS.md): inventário de redistribuição.
- [25 — Linhagem histórica e separação de pacotes](25-CONTINUIDADE-0.9.9-0.9.11.md).
- [27 — Migração pública e critérios finais](27-PREPARACAO-PUBLICACAO.md).

- [28 — Plano sequencial até V1 e entrega da Etapa 1](28-ETAPAS-V1.md).

## Histórico técnico (versões anteriores)
Arquivos de auditoria e evolução, preservados **como referências históricas, não declarações de testes atuais**:
- [12 — Auditoria MIDI](12-AUDITORIA-RECONHECIMENTO-MIDI-MAOS.md)
- [13 — Correções MIDI](13-CORRECOES-MIDI-0.9.1.md)
- [14 — Teclado de duas mãos](14-TECLADO-DUAS-MAOS.md)
- [16 — Backup e consistência](16-BACKUP-MIDI-CONSISTENCIA.md)
- [17 — Espera e calibração](17-REGRAS-ESPERA-CALIBRACAO.md)
- [18 — Motor musical](18-MOTOR-MUSICAL-0.9.5.md)
- [19 — Percurso musical](19-PERCURSO-MUSICAL-0.9.6.md)
- [20 — Claves](20-NOTACAO-CLAVES-0.9.7.md)
- [21 — Quiálteras](21-QUIALTERAS-LIGADURAS-VOZES.md)
- [22 — Polifonia](22-POLIFONIA-QUIALTERAS-VIGAS-0.9.9.md)
- [23 — Notas de graça](23-NOTAS-DE-GRACA-ACIDENTES-0.9.10.md)
- [24 — Auditoria 0.9.11](24-AUDITORIA-NOTACAO-MIDI-ETAPAS-1-3.md)

O índice do histórico privado, instruções de assinatura beta antiga e configuração de runner pessoal **não** são documentos operacionais deste repositório. O `AGENTS.md` público prevalece quando houver divergências.

- [29 — Diagnóstico local de desempenho e lifecycle](29-DESEMPENHO-LIFECYCLE.md).

- [30 — Fixtures compartilhadas do motor musical](30-FIXTURES-MOTOR-MUSICAL.md).

- [31 — Guia visual expressivo](31-GUIA-EXPRESSIVO.md).

- [32 — Continuidade da sessão MIDI](32-SESSAO-MIDI.md).

- [33 — Perfis com identidade estável](33-PERFIS-ESTAVEIS.md).

- [34 — Biblioteca local, busca e organização](34-BIBLIOTECA-LOCAL.md).

- [35 — Histórico e metas locais](35-HISTORICO-E-METAS.md)

- [36 — Importação não destrutiva](36-IMPORTACAO-SEGURA.md)

- [37 — Importação MIDI](37-IMPORTACAO-MIDI.md)

- [38 — Compatibilidade de dados](38-COMPATIBILIDADE-DE-DADOS.md)

- [39 — Limites MusicXML](39-LIMITES-MUSICXML.md)

- [40 — Aceite e atualização](40-ACEITE-E-ATUALIZACAO.md)

- [41 — Desempenho do guia com notas longas](41-DESEMPENHO-GUIA-SUSTENTADO.md)

- [42 — Codificação MusicXML](42-CODIFICACAO-MUSICXML.md)

- [43 — Nomes legados](43-NOMES-LEGADOS.md)

- [44 — APK de distribuição](44-APK-DISTRIBUICAO.md)

- [45 — Laboratório Musical: escopo aprovado, primeira entrega e continuidade](45-LABORATORIO-ESCOPO-E-CONTINUIDADE.md)
- [46 — Biblioteca em grade compacta](46-BIBLIOTECA-GRADE-COMPACTA.md)
- [47 — Nome da nota ao tocar na partitura](47-NOME-DA-NOTA-TOQUE.md)
- [48 — Laboratório: escalas e arpejos por sequência](48-LAB-SEQUENCIAS.md)

- [49 — Cursor fixo antes das notas no estudo](49-CURSOR-ANTES-NOTAS.md)

- [50 — Modo Espera: iniciar e preparação visual](50-ESPERA-PREPARACAO.md)

- [51 — Vigas inferidas por métrica](51-VIGAS-INFERIDAS.md)
- [52 — Reconhecimento livre de padrões](52-LAB-PADROES-LIVRES.md)
- [53 — Catálogo pesquisável do Laboratório](53-LAB-CATALOGO.md)
- [54 — Demonstração musical USB-MIDI](54-LAB-DEMONSTRACAO-MIDI.md)
- [55 — Prática guiada sequencial no Laboratório](55-LAB-PRATICA-SEQUENCIAL.md)

- [59 — Análise automática e Estudo adaptável](59-ESTUDO-ADAPTAVEL.md).

- [75 ? Descobrir: layout estavel e validacao rapida](75-DESCOBRIR-LAYOUT-ESTAVEL-E-PAUTA-PROFISSIONAL.md)


## Criação C1 — execução

- [76 — Especificação aprovada](76-CRIACAO-C1-ESCOPO-E-CONTINUIDADE.md)
- [78 — Implementação, componentes, testes e limites](78-CREACAO-C1-IMPLEMENTACAO.md)
- [Prompt completo de execução e integração](prompts/CRIACAO_C1_EXECUCAO_COMPLETA.md)
- [Histórico de alterações](CHANGELOG.md)
