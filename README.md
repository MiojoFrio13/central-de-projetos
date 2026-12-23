# Central de projetos

Índice dos meus sites e apps, cada um numa pasta: o que faz, em que pé está e onde abrir.

**Site:** https://miojofrio13.github.io/central-de-projetos/

## O que tem

- **Painel:** último projeto mexido, novidades e situação dos links.
- **Fichário:** uma pasta por projeto, com favoritos, filtros e ordenação.
- **Mapa:** cada área é uma linha e cada projeto, uma estação.
- **Abrir rápido:** Ctrl+K, digite o nome e aperte Enter.
- **Detalhes:** print, resumo completo, histórico e projetos ligados. O endereço `#pasta=<id>` abre direto.

Favoritos, tema e projetos criados pelo botão "Adicionar projeto" ficam só no navegador de cada aparelho.

## Adicionar um projeto

1. Inclua o card na lista `BASE` e o desenho em `ART`, no `index.html`.
2. Opcional: salve um print em `prints/<id>.jpg` e inclua o id em `PRINTS`.
3. Opcional: ligue a outro projeto na lista `LIGA`.
4. Faça commit e push.

Datas e histórico entram sozinhos, a partir do link do GitHub que estiver no card.

## Conferência automática

**Para ativar:** copie `scripts/conferir.yml` para `.github/workflows/conferir.yml` e faça push. Enquanto isso, a página usa `dados/status.json`, que pode ser atualizado com `node scripts/conferir.mjs dados/status.json`.

Depois de ativado, roda todo dia às 6h17 e a cada push. Ele executa `scripts/conferir.mjs`, que busca datas e histórico no GitHub, testa os links e grava o resultado na ramificação `status`. Se um link cair, a execução falha e o GitHub avisa por e-mail.
