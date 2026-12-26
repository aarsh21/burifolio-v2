<script lang="ts">
	import PageHead from '#lib/components/PageHead.svelte';
	import ProjectCard from '#lib/components/ProjectCard.svelte';
	import { projects } from '#lib/data/projects.ts';
</script>

<PageHead
	title="Projects"
	description="Selected open source projects in AI inference, Android development, video capture, self-hosting and Linux gaming."
/>

<main>
	<h1 class="mb-8 text-4xl font-bold text-white">
		<span class="mr-2 text-accent">*</span>
		projects
	</h1>

	<div class="space-y-12">
		{#each projects as project (project.title)}
			<ProjectCard {...project} />
		{/each}
	</div>
</main>
