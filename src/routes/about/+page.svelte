<script lang="ts">
	import PageHead from '#lib/components/PageHead.svelte';
	import { NumberTicker } from '#lib/components/magic/number-ticker/index.ts';
	import { ShineBorder } from '#lib/components/magic/shine-border/index.ts';
	import { aboutContent, siteConfig } from '#lib/data/site.ts';
</script>

<PageHead
	title="About"
	description="My background in web development and AI engineering, the software I run at home and the tools I use."
/>

<main class="space-y-8">
	<header class="relative overflow-hidden rounded-sm border border-gray-800 p-6 sm:p-8">
		<ShineBorder borderWidth={1} duration={14} shineColor={['#8259c8', '#6b3fa0']} />
		<div class="flex flex-col gap-6 sm:flex-row sm:items-center">
			<div
				class="relative h-28 w-28 overflow-hidden rounded-full border border-gray-800 bg-gray-900"
			>
				<picture>
					<source srcset="/profile.avif" type="image/avif" />
					<source srcset="/profile.webp" type="image/webp" />
					<img
						alt={siteConfig.name}
						class="h-full w-full object-cover"
						height="112"
						src={siteConfig.avatar}
						width="112"
					/>
				</picture>
			</div>

			<div class="space-y-3">
				<h1 class="text-4xl font-bold text-white">
					<span class="mr-2 text-accent">*</span>
					about
				</h1>
				<p class="text-xl text-white">{siteConfig.name}</p>
				<p class="text-gray-400">{siteConfig.currentRole}</p>
				<p class="text-gray-400">{siteConfig.location}</p>
			</div>
		</div>
	</header>

	<div class="grid gap-6 md:grid-cols-2">
		<section class="border border-gray-800 p-6">
			<h2 class="mb-4 text-lg font-semibold text-white">background</h2>
			<div class="space-y-4 text-gray-300">
				{#each aboutContent.story as paragraph (paragraph)}
					<p>{paragraph}</p>
				{/each}
			</div>
		</section>

		<section class="border border-gray-800 p-6">
			<h2 class="mb-4 text-lg font-semibold text-white">independent projects</h2>
			<div class="space-y-4 text-gray-300">
				{#each aboutContent.interests as paragraph (paragraph)}
					<p>{paragraph}</p>
				{/each}
			</div>
		</section>
	</div>

	<section class="border border-gray-800 p-6">
		<h2 class="mb-4 text-lg font-semibold text-white">
			tools I use
			<span class="ml-2 text-sm font-normal text-gray-400">
				<NumberTicker value={aboutContent.stack.length} delay={0.5} class="font-bold text-accent" /> technologies
			</span>
		</h2>
		<div class="flex flex-wrap gap-2">
			{#each aboutContent.stack as tech (tech)}
				<span class="rounded bg-gray-800/50 px-2 py-1 text-sm text-gray-300">{tech}</span>
			{/each}
		</div>
	</section>
</main>
