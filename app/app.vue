<script setup>
useHead({
  meta: [
    { name: 'viewport', content: 'width=device-width, initial-scale=1' }
  ],
  link: [
    { rel: 'icon', href: '/favicon.ico' }
  ],
  htmlAttrs: {
    lang: 'ko'
  }
})

useSeoMeta({
  title: 'wowhit',
  description: 'App · Web · Watch 앱 개발 포트폴리오',
  ogTitle: 'wowHit',
  ogDescription: 'App · Web · Watch 앱 개발 포트폴리오',
  ogImage: 'https://wowhit.org/apps/ylcompany.png',
  twitterCard: 'summary'
})
</script>

<template>
  <UApp>
    <UHeader>
      <template #left>
        <NuxtLink to="/">
          <AppLogo />
        </NuxtLink>
      </template>

      <template #right>
        <NuxtLink
          to="/guide"
          class="text-sm text-muted hover:text-default flex items-center gap-1.5"
        >
          <UIcon
            name="i-lucide-book-open-text"
            class="size-4"
          />
          이용 안내
        </NuxtLink>
        <NuxtLink
          to="/3d"
          class="text-sm text-muted hover:text-default flex items-center gap-1.5"
        >
          <UIcon
            name="i-lucide-box"
            class="size-4"
          />
          3D
        </NuxtLink>
        <NuxtLink
          to="/qr"
          class="text-sm text-muted hover:text-default flex items-center gap-1.5"
        >
          <UIcon
            name="i-lucide-scan-qr-code"
            class="size-4"
          />
          QR 변환
        </NuxtLink>
        <a
          href="https://vibe.wowhit.org"
          class="text-sm text-muted hover:text-default flex items-center gap-1.5"
        >
          <UIcon
            name="i-lucide-sparkles"
            class="size-4"
          />
          폰 코딩
        </a>
        <UColorModeButton />
      </template>
    </UHeader>

    <UMain>
      <NuxtPage />
    </UMain>

    <UFooter>
      <template #left>
        <div class="flex items-center gap-3">
          <img
            src="/apps/ylcompany.png"
            alt="YL Company"
            class="size-8 rounded-lg"
          >
          <div class="text-sm text-muted space-y-0.5">
            <p>© {{ new Date().getFullYear() }} wowHit. All rights reserved.</p>
            <p>Powered by YL Company (Yoon &amp; Lee) | 사업자등록번호: 515-68-00370</p>
          </div>
        </div>
      </template>
    </UFooter>
  </UApp>
</template>
