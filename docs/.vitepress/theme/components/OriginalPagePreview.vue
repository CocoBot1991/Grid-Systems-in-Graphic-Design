<script setup lang="ts">
import { ref } from 'vue'
import { withBase } from 'vitepress'
import { ENABLE_ORIGINAL_PREVIEW } from '../featureFlags'

interface PageItem {
  bookPage: number
  src: string
}

const props = defineProps<{
  pages: PageItem[]
  lang?: 'zh' | 'en'
}>()

const isOpen = ref(false)
const activeZoom = ref<PageItem | null>(null)
</script>

<template>
  <section v-if="ENABLE_ORIGINAL_PREVIEW && pages && pages.length" class="original-preview-box">
    <button type="button" class="preview-toggle" @click="isOpen = !isOpen">
      <span class="preview-title">
        {{
          lang === 'en'
            ? `Original Book Layout Reference (pp. ${pages[0].bookPage}–${pages[pages.length - 1].bookPage})`
            : `查看原书排版参考页（第 ${pages[0].bookPage}–${pages[pages.length - 1].bookPage} 页）`
        }}
      </span>
      <span class="preview-badge">{{ isOpen ? (lang === 'en' ? 'Hide' : '收起') : (lang === 'en' ? 'Expand' : '展开') }}</span>
    </button>

    <div v-if="isOpen" class="preview-grid">
      <figure
        v-for="item in pages"
        :key="item.bookPage"
        class="preview-card"
        @click="activeZoom = item"
      >
        <img :src="withBase(item.src)" :alt="`Page ${item.bookPage}`" loading="lazy" />
        <figcaption>
          {{ lang === 'en' ? `p. ${item.bookPage}` : `原书第 ${item.bookPage} 页` }}
        </figcaption>
      </figure>
    </div>

    <Teleport to="body">
      <div v-if="activeZoom" class="preview-lightbox" @click="activeZoom = null">
        <div class="lightbox-inner" @click.stop>
          <img :src="withBase(activeZoom.src)" :alt="`Page ${activeZoom.bookPage}`" />
          <div class="lightbox-bar">
            <span>{{ lang === 'en' ? `Original Page ${activeZoom.bookPage}` : `原书排版第 ${activeZoom.bookPage} 页` }}</span>
            <button type="button" @click="activeZoom = null">{{ lang === 'en' ? 'Close' : '关闭' }}</button>
          </div>
        </div>
      </div>
    </Teleport>
  </section>
</template>

<style scoped>
.original-preview-box {
  margin-top: 2.5rem;
  border: 1px solid var(--vp-c-divider);
  border-radius: 8px;
  background: var(--vp-c-bg-soft);
  overflow: hidden;
}

.preview-toggle {
  width: 100%;
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0.85rem 1.1rem;
  font-size: 0.92rem;
  font-weight: 600;
  color: var(--vp-c-text-1);
  background: transparent;
  cursor: pointer;
}

.preview-badge {
  font-size: 0.8rem;
  padding: 0.15rem 0.55rem;
  border-radius: 999px;
  border: 1px solid var(--vp-c-divider);
  color: var(--vp-c-text-2);
}

.preview-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(190px, 1fr));
  gap: 1rem;
  padding: 0 1.1rem 1.1rem;
}

.preview-card {
  margin: 0;
  cursor: zoom-in;
  border: 1px solid var(--vp-c-divider);
  border-radius: 6px;
  background: #ffffff;
  overflow: hidden;
  transition: transform 0.15s ease, box-shadow 0.15s ease;
}

.preview-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 16px rgba(0, 0, 0, 0.08);
}

.preview-card img {
  display: block;
  width: 100%;
  height: auto;
}

.preview-card figcaption {
  padding: 0.45rem 0.6rem;
  font-size: 0.78rem;
  text-align: center;
  color: #555;
  border-top: 1px solid #eee;
}

.preview-lightbox {
  position: fixed;
  inset: 0;
  z-index: 9999;
  background: rgba(0, 0, 0, 0.82);
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 1.5rem;
}

.lightbox-inner {
  max-width: 92vw;
  max-height: 92vh;
  display: flex;
  flex-direction: column;
  background: #fff;
  border-radius: 8px;
  overflow: hidden;
}

.lightbox-inner img {
  max-width: 90vw;
  max-height: 82vh;
  object-fit: contain;
  display: block;
}

.lightbox-bar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 0.6rem 1rem;
  font-size: 0.85rem;
  color: #222;
  background: #f5f5f5;
}

.lightbox-bar button {
  padding: 0.2rem 0.7rem;
  border-radius: 4px;
  border: 1px solid #ccc;
  background: #fff;
  cursor: pointer;
}
</style>
