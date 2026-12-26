<script module lang="ts">
	import PostHeading from '#lib/components/PostHeading.svelte';
	export {
		PostHeading as h2,
		PostHeading as h3,
		PostHeading as h4,
		PostHeading as h5,
		PostHeading as h6
	};
</script>

<script lang="ts">
	import PageHead from '#lib/components/PageHead.svelte';
	import type { Snippet } from 'svelte';
	import type { BlogPostMeta } from '#lib/types/content.ts';
	import { page } from '$app/state';

	import { siteConfig } from '#lib/data/site.ts';
	import { formatDateLong } from '#lib/utils/date.ts';

	let {
		title,
		description,
		date,
		draft = false,
		children
	}: BlogPostMeta & { children: Snippet } = $props();

	const canonicalUrl = $derived(`${siteConfig.url}${page.url.pathname}`);
	const imageUrl = $derived(`${siteConfig.url}/og/blog?title=${encodeURIComponent(title)}`);
	const structuredData = $derived(
		JSON.stringify({
			'@context': 'https://schema.org',
			'@type': 'BlogPosting',
			headline: title,
			datePublished: date,
			dateModified: date,
			description,
			image: imageUrl,
			url: canonicalUrl,
			author: {
				'@type': 'Person',
				name: siteConfig.name
			}
		})
	);
	const jsonLdTag = $derived(
		'<script type="application/ld+json">' +
			structuredData.replace(/</g, '\\u003c') +
			'<' +
			'/script>'
	);
</script>

<PageHead {title} {description} image={imageUrl} article />
<svelte:head>
	<!-- eslint-disable-next-line svelte/no-at-html-tags -->
	{@html jsonLdTag}
</svelte:head>

<section>
	{#if draft}
		<div
			class="mb-6 rounded-lg border border-yellow-500/20 bg-yellow-500/10 px-4 py-3 text-sm text-yellow-500"
		>
			This post is a draft and is not listed publicly.
		</div>
	{/if}

	<h1 class="mb-4 text-4xl font-bold text-white">
		<span class="mr-2 text-accent">*</span>
		{title}
	</h1>

	<div class="mb-8 flex items-center justify-between text-sm text-gray-400">
		<span>{formatDateLong(date)}</span>
	</div>

	<article
		class="prose max-w-none prose-invert prose-headings:text-white prose-a:text-white hover:prose-a:underline"
	>
		{@render children()}
	</article>
</section>
