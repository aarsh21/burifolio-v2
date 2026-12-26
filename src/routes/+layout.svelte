<script lang="ts">
	import Navbar from '#lib/components/Navbar.svelte';
	import { DotPattern } from '#lib/components/magic/dot-pattern/index.ts';
	import { siteConfig } from '#lib/data/site.ts';
	import './layout.css';

	let { children } = $props();
</script>

<svelte:head>
	<title>{siteConfig.name}</title>
	<meta content={siteConfig.name} property="og:site_name" />
	<meta content="summary_large_image" name="twitter:card" />
	<meta content="@buhhfps" name="twitter:creator" />
	<link href="/favicon.ico" rel="icon" />
	<link href="/profile.jpg" rel="apple-touch-icon" />
	<script
		defer
		src="https://analytics.hyorinmaru.me/script.js"
		data-website-id="be1b6d6e-0876-42d9-8751-a8d0055d2992"
	></script>
</svelte:head>

<div class="relative mx-auto min-h-screen max-w-4xl px-4 py-8 pb-24 font-mono antialiased sm:pb-12">
	<DotPattern
		class="fixed inset-0 -z-10 [mask-image:radial-gradient(ellipse_at_center,black_30%,transparent_70%)] opacity-[0.15]"
		width={24}
		height={24}
		cr={1}
		cx={1}
		cy={1}
	/>
	<Navbar />
	{@render children()}
</div>
