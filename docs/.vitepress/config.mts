import fs from 'node:fs'
import path from 'node:path'
import { fileURLToPath } from 'node:url'
import { defineConfig, type DefaultTheme } from 'vitepress'

const __dirname = path.dirname(fileURLToPath(import.meta.url))
const chaptersSpec = JSON.parse(
  fs.readFileSync(path.resolve(__dirname, '../../specs/chapters.json'), 'utf-8')
)

const REPO_BASE = '/Grid-Systems-in-Graphic-Design/'
const GITHUB_OWNER_URL = 'https://github.com/CocoBot1991'
const GITHUB_REPO_URL = `${GITHUB_OWNER_URL}/Grid-Systems-in-Graphic-Design`

function buildSidebar(lang: 'zh' | 'en'): DefaultTheme.SidebarItem[] {
  const prefix = lang === 'zh' ? '/chapters/' : '/en/chapters/'
  return chaptersSpec.groups.map((group: any) => {
    const items = chaptersSpec.chapters
      .filter((ch: any) => ch.group === group.id)
      .map((ch: any) => ({
        text: lang === 'zh' ? ch.title_zh : ch.title_en,
        link: `${prefix}${ch.id}`
      }))
    return {
      text: lang === 'zh' ? group.title_zh : group.title_en,
      collapsed: false,
      items
    }
  })
}

export default defineConfig({
  base: REPO_BASE,
  lastUpdated: true,
  cleanUrls: true,
  ignoreDeadLinks: true,

  head: [
    ['meta', { name: 'theme-color', content: '#111111' }]
  ],

  themeConfig: {
    search: {
      provider: 'local',
      options: {
        locales: {
          root: {
            translations: {
              button: { buttonText: '搜索全书', buttonAriaLabel: '搜索全书' },
              modal: {
                noResultsText: '未找到相关内容',
                resetButtonTitle: '清除查询',
                footer: { selectText: '选择', navigateText: '切换', closeText: '关闭' }
              }
            }
          }
        }
      }
    },
    socialLinks: [
      { icon: 'github', link: GITHUB_REPO_URL }
    ]
  },

  locales: {
    root: {
      label: '简体中文',
      lang: 'zh-CN',
      title: '平面设计中的网格系统',
      description: '约瑟夫·米勒·布罗克曼经典著作《平面设计中的网格系统》网页阅读版',
      themeConfig: {
        nav: [
          { text: '首页', link: '/' },
          { text: '开始阅读', link: '/chapters/01-foreword' },
          { text: '样章（页边距）', link: '/chapters/11-margin-proportions' }
        ],
        sidebar: buildSidebar('zh'),
        outline: { label: '本页目录', level: [2, 3] },
        docFooter: { prev: '上一章', next: '下一章' },
        lastUpdated: { text: '最后更新' },
        editLink: {
          pattern: `${GITHUB_REPO_URL}/edit/main/docs/:path`,
          text: '在 GitHub 上纠错此页'
        }
      }
    },
    en: {
      label: 'English',
      lang: 'en-US',
      title: 'Grid Systems in Graphic Design',
      description: 'Web reading edition of Josef Müller-Brockmann’s Grid Systems in Graphic Design',
      themeConfig: {
        nav: [
          { text: 'Home', link: '/en/' },
          { text: 'Start Reading', link: '/en/chapters/01-foreword' },
          { text: 'Sample (Margins)', link: '/en/chapters/11-margin-proportions' }
        ],
        sidebar: buildSidebar('en'),
        outline: { label: 'On this page', level: [2, 3] },
        docFooter: { prev: 'Previous Chapter', next: 'Next Chapter' },
        lastUpdated: { text: 'Last updated' },
        editLink: {
          pattern: `${GITHUB_REPO_URL}/edit/main/docs/:path`,
          text: 'Edit this page on GitHub'
        }
      }
    }
  }
})
