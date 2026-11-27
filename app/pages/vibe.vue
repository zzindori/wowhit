<script setup lang="ts">
useSeoMeta({
  title: '폰으로 바이브 코딩하기 — wowhit',
  description: '말로 프로그램을 짜는 바이브 코딩, 막상 하려면 복잡하죠. 폰에서 메신저처럼 얘기하면 뚝딱 만들어지는 환경을 세팅해 드립니다.',
  ogTitle: '폰으로 바이브 코딩하기',
  ogDescription: '말로 얘기하면 앱·웹·게임이 뚝딱. 복잡한 설정 없이, 폰으로 바로 시작하는 바이브 코딩 환경 세팅.'
})

const makes = [
  { icon: 'i-lucide-gamepad-2', title: '게임', desc: '테트리스·퍼즐을 말로 만들어 바로 플레이' },
  { icon: 'i-lucide-layout-dashboard', title: '웹·도구', desc: '가계부·메모·계산기 같은 나만의 도구' },
  { icon: 'i-lucide-code-2', title: 'Vue·앱', desc: '회사에서 쓰는 Vue, 안드로이드 앱까지' }
]

const costs = [
  { t: '서버 (입문)', d: '게임·웹·도구 — 대부분 이걸로 충분', p: '월 6,000원~' },
  { t: '서버 (확장)', d: 'Vue·앱 빌드까지', p: '월 14,000원~' },
  { t: 'Claude Pro', d: '코딩을 시킬 AI · 각자 가입', p: '월 30,000원' }
]

const steps = [
  { t: '서버 빌리기', d: '제일 싼 서버 하나 (월 6,000원부터)' },
  { t: '세팅 한 줄', d: '전달받은 스크립트 한 번 실행 — 복잡한 건 전부 자동' },
  { t: 'Claude 로그인', d: '본인 Claude 계정으로 한 번' },
  { t: '폰에서 시작', d: '앱에서 로그인만 하면, 말로 시키면 끝' }
]

const faqs = [
  {
    label: '정말 프로그래밍을 몰라도 되나요?',
    content: '네. 폰 Claude 앱에서 "테트리스 만들어 줘"처럼 말로 시키면 됩니다. 만들어진 것은 바로 주소로 열어 볼 수 있어요. 복잡한 설정은 세팅이 다 해 두기 때문에, 쓰는 사람은 로그인만 하면 됩니다.'
  },
  {
    label: '돈은 매달 얼마나 드나요?',
    content: '서버(제일 싼 것 월 약 6,000원부터, Vue·앱까지면 약 14,000원)와 Claude Pro 구독(월 약 3만 원)입니다. 서버는 쓴 날만큼만 내는 요금제라 하루만 써 보고 지울 수도 있습니다. 금액은 가입 시 확인이 필요합니다.'
  },
  {
    label: '세팅 서비스는 뭘 주나요?',
    content: '빈 서버를 폰 바이브 코딩 환경으로 한 번에 바꿔 주는 세팅 스크립트와, 처음부터 끝까지 1:1 안내를 드립니다. 직접 하면 며칠 걸리는 설치·설정을 몇 분으로 줄여 줍니다.'
  },
  {
    label: '노트북에서도 되나요?',
    content: '됩니다. 폰 앱뿐 아니라 노트북 브라우저(claude.ai/code)에서도 같은 계정으로 로그인하면 같은 서버에 붙습니다. 폴더블 폰이면 덱스(DeX) 큰 화면으로 쓰기도 좋습니다.'
  },
  {
    label: '회사 소스를 올려도 되나요?',
    content: '회사 규정을 먼저 확인하세요. 보안이 엄격한 곳(금융권 등)은 외부에 소스를 올리는 것이 금지일 수 있습니다. 개인 연습·개인 프로젝트 용도를 권장합니다.'
  }
]
</script>

<template>
  <UPageSection>
    <div class="max-w-2xl mx-auto px-1">
      <!-- 뒤로 -->
      <NuxtLink
        to="/"
        class="inline-flex items-center gap-1 text-sm text-muted hover:text-default mb-10"
      >
        <UIcon
          name="i-lucide-arrow-left"
          class="size-4"
        />
        목록으로
      </NuxtLink>

      <!-- 히어로 -->
      <div class="text-center">
        <div class="inline-flex items-center gap-1.5 px-3 py-1 rounded-full bg-primary/10 text-primary text-xs font-semibold mb-6">
          <UIcon
            name="i-lucide-sparkles"
            class="size-3.5"
          />
          세팅해 드립니다
        </div>
        <h1 class="text-4xl sm:text-5xl font-extrabold leading-[1.15] tracking-tight">
          말로 얘기하면<br>
          <span class="text-primary">앱이 뚝딱</span>
        </h1>
        <p class="text-base text-muted leading-relaxed mt-5 max-w-md mx-auto">
          바이브 코딩, 막상 하려면 너무 복잡하죠.<br>
          폰으로 메신저처럼 말만 하면 되게 만들어 드려요.
        </p>
      </div>

      <!-- 채팅 목업 -->
      <div class="mt-10 mx-auto max-w-sm border border-default rounded-3xl p-4 bg-elevated/40 space-y-3 shadow-sm">
        <div class="flex justify-end">
          <div class="bg-primary text-inverted text-sm rounded-2xl rounded-br-md px-4 py-2.5 max-w-[80%]">
            테트리스 만들어 줘
          </div>
        </div>
        <div class="flex justify-start">
          <div class="bg-default border border-default text-sm rounded-2xl rounded-bl-md px-4 py-2.5 max-w-[85%]">
            <div class="flex items-center gap-1.5 text-primary font-medium mb-1">
              <UIcon
                name="i-lucide-check-circle"
                class="size-4"
              />
              만들었어요
            </div>
            <span class="text-muted">아래 주소에서 바로 해 보세요 👇</span>
          </div>
        </div>
        <div class="flex items-center gap-2 bg-default border border-default rounded-xl px-3 py-2.5">
          <UIcon
            name="i-lucide-gamepad-2"
            class="size-5 text-primary shrink-0"
          />
          <span class="text-sm font-medium truncate">내서버주소/tetris</span>
        </div>
      </div>

      <!-- 직접 하면 vs 세팅받으면 -->
      <div class="mt-16 grid grid-cols-2 gap-3">
        <div class="rounded-2xl border border-default p-5 text-center">
          <UIcon
            name="i-lucide-frown"
            class="size-7 text-error mx-auto mb-3"
          />
          <div class="font-bold text-sm mb-1">
            직접 하면
          </div>
          <p class="text-xs text-muted leading-relaxed">
            서버·접속키·설치·보안…<br>깔다가 며칠, 결국 포기
          </p>
        </div>
        <div class="rounded-2xl border-2 border-primary bg-primary/5 p-5 text-center">
          <UIcon
            name="i-lucide-smile"
            class="size-7 text-primary mx-auto mb-3"
          />
          <div class="font-bold text-sm mb-1">
            세팅받으면
          </div>
          <p class="text-xs text-muted leading-relaxed">
            명령 한 줄, 몇 분 끝<br>로그인만 하면 바로 시작
          </p>
        </div>
      </div>

      <!-- 뭘 만드나 -->
      <div class="mt-16">
        <h2 class="text-xl font-bold text-center mb-6">
          뭘 만들 수 있나요
        </h2>
        <div class="space-y-3">
          <div
            v-for="(m, i) in makes"
            :key="i"
            class="flex items-center gap-4 rounded-2xl border border-default p-4"
          >
            <div class="size-11 rounded-xl bg-primary/10 flex items-center justify-center shrink-0">
              <UIcon
                :name="m.icon"
                class="size-5 text-primary"
              />
            </div>
            <div>
              <div class="font-semibold text-sm">
                {{ m.title }}
              </div>
              <p class="text-xs text-muted mt-0.5">
                {{ m.desc }}
              </p>
            </div>
          </div>
        </div>
      </div>

      <!-- 비용 -->
      <div class="mt-16">
        <h2 class="text-xl font-bold text-center mb-2">
          얼마나 드나요
        </h2>
        <p class="text-xs text-muted text-center mb-6">
          제일 싼 것부터 · 서버는 쓴 날만큼만 (대략 금액)
        </p>
        <div class="rounded-2xl border border-default divide-y divide-default overflow-hidden">
          <div
            v-for="(c, i) in costs"
            :key="i"
            class="flex items-center justify-between px-4 py-3.5"
          >
            <div>
              <div class="font-semibold text-sm">
                {{ c.t }}
              </div>
              <div class="text-xs text-muted">
                {{ c.d }}
              </div>
            </div>
            <div class="font-bold text-primary text-sm shrink-0 pl-3">
              {{ c.p }}
            </div>
          </div>
        </div>
        <p class="text-xs text-muted text-center mt-3 leading-relaxed">
          코딩은 API로 쓰면 금방 비싸지지만, 정액 구독은 많이 써도 더 안 나와서 훨씬 쌉니다.
        </p>
      </div>

      <!-- 어떻게 -->
      <div class="mt-16">
        <h2 class="text-xl font-bold text-center mb-6">
          시작은 네 단계
        </h2>
        <div class="space-y-3">
          <div
            v-for="(s, i) in steps"
            :key="i"
            class="flex items-center gap-4 rounded-2xl border border-default p-4"
          >
            <span class="size-8 rounded-full bg-primary text-inverted text-sm font-bold flex items-center justify-center shrink-0">{{ i + 1 }}</span>
            <div>
              <div class="font-semibold text-sm">
                {{ s.t }}
              </div>
              <p class="text-xs text-muted mt-0.5">
                {{ s.d }}
              </p>
            </div>
          </div>
        </div>
      </div>

      <!-- FAQ -->
      <div class="mt-16">
        <h2 class="text-xl font-bold text-center mb-5">
          자주 묻는 질문
        </h2>
        <UAccordion
          :items="faqs"
          :ui="{ item: 'border-b border-default' }"
        />
      </div>

      <!-- CTA -->
      <div class="mt-16 text-center rounded-3xl bg-primary/5 border border-primary/20 p-8">
        <h2 class="text-2xl font-bold mb-2">
          세팅, 대신 해 드립니다
        </h2>
        <p class="text-sm text-muted max-w-sm mx-auto leading-relaxed mb-6">
          서버만 준비하시면, 처음부터 끝까지 1:1로 안내해
          폰으로 바이브 코딩을 바로 시작하게 해 드려요.
        </p>
        <UButton
          color="primary"
          size="xl"
          disabled
          icon="i-lucide-store"
        >
          스마트스토어 준비 중
        </UButton>
      </div>
    </div>
  </UPageSection>
</template>
