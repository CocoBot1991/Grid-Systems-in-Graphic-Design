import DefaultTheme from 'vitepress/theme'
import type { Theme } from 'vitepress'
import OriginalPagePreview from './components/OriginalPagePreview.vue'
import './custom.css'

export default {
  extends: DefaultTheme,
  enhanceApp({ app }) {
    app.component('OriginalPagePreview', OriginalPagePreview)
  }
} satisfies Theme
