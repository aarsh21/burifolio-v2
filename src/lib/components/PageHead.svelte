<script lang="ts">
	import { page } from '$app/state';
	import { siteConfig } from '#lib/data/site.ts';

	type Props = {
		title?: string;
		description?: string;
		image?: string;
		article?: boolean;
	};

	let { title, description = siteConfig.description, image, article = false }: Props = $props();
	const pageTitle = $derived(title ? `${title} | ${siteConfig.name}` : siteConfig.name);
	const canonical = $derived(`${siteConfig.url}${page.url.pathname}`);
	const imageUrl = $derived(
		image ??
			`${siteConfig.url}/og/home${title ? '?title=' + encodeURIComponent(title.toLowerCase()) : ''}`
	);
</script>

<svelte:head>
	<title>{pageTitle}</title>
	<meta content={description} name="description" />
	<link href={canonical} rel="canonical" />
	<meta content={title ?? siteConfig.name} property="og:title" />
	<meta content={description} property="og:description" />
	<meta content={article ? 'article' : 'website'} property="og:type" />
	<meta content={canonical} property="og:url" />
	<meta content={imageUrl} property="og:image" />
	<meta content={title ?? siteConfig.name} name="twitter:title" />
	<meta content={description} name="twitter:description" />
	<meta content={imageUrl} name="twitter:image" />
</svelte:head>
