# 07 — Cookies, pixels, analytics e SDKs de rastreamento

Base: arts. 6º, 7º, 8º, 9º e 18 da LGPD; **Guia Orientativo da ANPD sobre Cookies e Proteção de Dados Pessoais (out/2022)**; Marco Civil da Internet; CDC.

## Classificação

| Categoria | Exemplos | Base legal típica | Precisa de consentimento? |
|---|---|---|---|
| Estritamente necessários | sessão, autenticação, CSRF, balanceamento, carrinho, preferência de consentimento | legítimo interesse / execução de contrato | **Não** (mas informar na política/banner) |
| Desempenho/analytics | GA4, Matomo, Plausible, PostHog, Mixpanel, Amplitude | consentimento (regra prática); legítimo interesse só se agregado, sem compartilhamento para publicidade, com LIA e opt-out fácil | Em regra **sim** |
| Funcionalidade | idioma, tema, chat de suporte | legítimo interesse ou consentimento conforme o caso | Depende |
| Publicidade/marketing | Meta Pixel, Google Ads, TikTok Pixel, LinkedIn Insight, Hotjar/Clarity (session replay) | consentimento | **Sim** |
| Terceiros em geral | embeds de YouTube, mapas, widgets sociais | consentimento quando rastreiam | Em regra **sim** (use modo "privacidade aprimorada" ou carregue após clique) |

## Requisitos do banner (o que a ANPD considera boa prática)

- [ ] **Bloqueio prévio:** nenhum cookie/pixel não necessário é carregado antes do consentimento. Verifique na aba Network/Application do navegador com cache limpo.
- [ ] Botões **"Aceitar"** e **"Rejeitar"** no primeiro nível, com o mesmo destaque. "Rejeitar" escondido em "Configurações" é padrão enganoso.
- [ ] Sem caixas pré-marcadas (exceto necessários, que não são opcionais).
- [ ] Granularidade por categoria (e idealmente por fornecedor).
- [ ] Rolar a página ou continuar navegando **não** é consentimento.
- [ ] Link para a política de cookies com lista: nome, fornecedor, finalidade, duração, se é próprio ou de terceiro, se há transferência internacional.
- [ ] Revogar tão fácil quanto aceitar: link/botão permanente "Preferências de cookies" (rodapé).
- [ ] Registro do consentimento (versão, data, escolhas) — prova (art. 8º, §2º).
- [ ] Reapresentar o banner quando a lista/finalidades mudar ou após prazo razoável (ex.: 6–12 meses).
- [ ] **Cookie wall** (bloquear o site para quem recusa) é problemático quando o cookie não é necessário ao serviço.

## Implementação

### Google Consent Mode v2 (padrão negado)

```html
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('consent', 'default', {
    ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied',
    analytics_storage: 'denied', functionality_storage: 'granted', security_storage: 'granted',
    wait_for_update: 500
  });
</script>
<!-- depois carregue gtag.js / GTM -->
<script>
  // ao aceitar analytics:
  function onAcceptAnalytics(){ gtag('consent','update',{ analytics_storage:'granted' }); }
</script>
```

Atenção: Consent Mode em modo "advanced" ainda envia pings sem cookies ao Google antes do consentimento. Para bloqueio total, use modo "basic" (não carregar a tag até o consentimento).

### Carregamento condicional genérico

```html
<!-- O script só executa se o gestor de consentimento trocar o type -->
<script type="text/plain" data-consent="marketing" src="https://connect.facebook.net/en_US/fbevents.js"></script>
```

```js
function applyConsent(categories) {
  document.querySelectorAll('script[type="text/plain"][data-consent]').forEach(old => {
    if (!categories.includes(old.dataset.consent)) return;
    const s = document.createElement('script');
    if (old.src) s.src = old.src; else s.textContent = old.textContent;
    old.replaceWith(s);
  });
}
```

Bibliotecas open source de gestão de consentimento: `vanilla-cookieconsent` (orestbida), Klaro, Osano (CMP comercial), CookieYes, Cookiebot (comerciais). Verifique se a escolhida faz bloqueio prévio de verdade.

### Next.js / React

- Não inserir `<Script>` de analytics/pixel no layout sem condição; renderize só quando `consent.analytics === true`.
- `@next/third-parties` (GoogleAnalytics) também deve ser condicionado.

### Apps mobile

- SDKs (Firebase Analytics, AppsFlyer, Adjust, Facebook SDK) inicializam por padrão → desativar coleta automática até consentimento (`setAnalyticsCollectionEnabled(false)`, `FacebookAutoLogAppEventsEnabled=false` etc.).
- iOS: App Tracking Transparency; Android: Advertising ID — respeitar recusa.

## Session replay e heatmaps (Hotjar, Clarity, LogRocket, FullStory)

- Tratam dados de navegação e podem capturar o que o usuário digita → **mascarar todos os inputs** por padrão, excluir páginas com dados sensíveis (checkout, saúde, documentos), carregar só com consentimento.

## Verificação rápida (para o agente)

1. Grep por: `gtag(`, `googletagmanager`, `fbq(`, `connect.facebook.net`, `hotjar`, `clarity.ms`, `tiktok`, `analytics.js`, `segment`, `mixpanel`, `amplitude`, `posthog`, `linkedin insight`, `doubleclick`.
2. Para cada ocorrência: está condicionado a consentimento? Onde está o gate?
3. Existe banner? Tem "Rejeitar" no primeiro nível? Há link persistente de preferências?
4. A política de cookies lista o que o código realmente carrega?
