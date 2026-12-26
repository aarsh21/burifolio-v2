<script lang="ts">
	import type { Snippet } from 'svelte';

	let { id, level, children }: { id: string; level: number; children: Snippet } = $props();
</script>

<svelte:element this={`h${level}`} {id}>
	<a href={`#${id}`} class="anchor">{@render children()}</a>
</svelte:element>
