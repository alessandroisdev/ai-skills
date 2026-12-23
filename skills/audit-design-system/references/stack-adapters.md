# Adaptadores de inspeção (não prescritivos)

Usar somente stacks detectadas. Inspecionar código, fonte de verdade, artefato efetivo e runtime; comandos são sugestões, respeitar ferramentas e instruções do projeto.

| Stack | Arquivos/origens a seguir | Riscos a confirmar |
|---|---|---|
| HTML/CSS/JS | HTML, templates em strings, stylesheets e ordem link/style, CSS custom properties, DOM builders, Shadow DOM, listeners | estilos inline, clonagem de markup, seletor global, semântica, estilos gerados |
| PHP/Blade/Laravel | composer.json, routes, resources/views, components, slots, @include, @class, layouts, Vite/mix, public, lang; classes de componentes; Livewire/Inertia | fragmentos duplicados, props/slots divergentes, assets antigos, classes dinâmicas, estados Livewire |
| Vue/Nuxt | package, .vue SFC, layouts, pages/router, props/emits/slots, provide/inject, scoped styles, global components, server/client rendering | deep selectors, overrides, v-if/v-bind classes, teleport e temas inconsistentes |
| React/Next/Remix | .jsx/.tsx, routes/app/pages, hooks/contexts, providers, CSS Modules, styled components, variants/class maps, SSR/RSC | múltiplos wrappers, prop forwarding, classes arbitrárias, provider ausente, hydration |
| Angular | angular.json, templates/componente, SCSS, directives, inputs/outputs, material theming, router | encapsulation, deep selectors, tema, overlay CDK |
| Svelte/SvelteKit | .svelte, routes, scoped CSS, slots/snippets, stores | estilos globais, variantes, composição e hidratação |
| Bootstrap | versão/config, utilitários, Sass variables/map (se houver), custom properties, imports e ordem, JS plugin, data attributes | duplicar variantes, override !important, version mix, markup de estado e overlay |
| Tailwind/outros utilities | versão e config CSS, theme/plugin, content/source, safelist, classes compostas/CVA, tokens | arbitrary values sem justificativa, classes dinâmicas ausentes no build, variantes inconsistentes |
| CSS-in-JS | styled/emotion/etc., theme provider, style objects, SSR/cache, variant recipes | hardcodes semânticos, duplicação, precedence e injeção |
| Web Components | custom elements, lit, shadow roots, ::part, slots, CSS custom props | escopo e propagação, acessibilidade, eventos |
| Django/Jinja/Flask | templates, extends/includes/macros, static, urls/views/forms | divergência de macro, classes e formulários |
| Rails/ERB | layouts, partials/helpers, assets, Hotwire/Turbo | estados parciais, duplicação e atualização |
| .NET/Razor/Blazor | .cshtml/.razor, shared/layout, components, wwwroot, scoping | CSS isolado, render modes e contêineres |
| Java/Kotlin/Python/Go/etc. | templates e funções que produzem UI, bundles, arquivos declarativos | UI gerada e estilos encapsulados; detectar por capacidade, não extensão |
| Desktop/mobile (se solicitado) | declarative layouts, UI kits, themes, widget tree e estados | adaptar unidade e critérios web conforme aplicabilidade comprovada, não fingir teste web nativo |

Investigar libs como Material UI, Ant Design, Vuetify, PrimeVue, shadcn/ui ou jQuery UI como infraestrutura, não presumir DS do produto. Verificar se existe contrato de composição direta das classes; "wrapper para tudo" não é requisito universal. Para monorepo verificar apps, packages compartilhados, versões e consumers reais. Para CMS/page builder inspecionar blocos, presets, custom CSS, conteúdo gerado, editor e saída.
