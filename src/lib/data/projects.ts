import type { Project, SectionItem } from '#lib/types/content.ts';

export const projects: Project[] = [
	{
		title: 'Open Factor',
		description:
			'An offline Android app for tracking strength training and nutrition. Its food database supports Indian dishes and household measures such as rotis and katoris.',
		highlights: [
			'Search recognises regional names and scripts. For example, roti, phulka and રોટલી return the same entry.',
			'The workout log carries forward the weight and reps from the previous session and recalculates personal records after edits.'
		],
		technologies: ['Kotlin', 'Jetpack Compose', 'Android'],
		href: 'https://github.com/aarsh21/open-factor'
	},
	{
		title: 'Better Clips',
		description:
			'An OBS Studio plugin that saves the last 30 seconds of gameplay with a keyboard shortcut. Players can keep the recording locally or share it as an unlisted YouTube video.',
		highlights: [
			'OBS keeps the local MP4 even if the YouTube upload fails.',
			'The browser editor supports trimming, vertical cropping, volume adjustments and text overlays.'
		],
		technologies: ['C++', 'OBS Studio', 'TypeScript'],
		href: 'https://github.com/aarsh21/better-clips'
	},
	{
		title: 'Qwen4 on NVIDIA DGX Spark',
		description:
			'I tuned vLLM to support eight concurrent 128K-token sessions on a single DGX Spark, up from three with the same memory budget.',
		highlights: [
			'In a retrieval test, Qwen4 recovered all 24 codes placed near the beginning, middle and end of eight simultaneous 123K-token prompts.',
			'The repository includes the serving configuration, benchmark scripts and results for each experiment.'
		],
		technologies: ['vLLM', 'Python', 'NVIDIA DGX Spark'],
		href: 'https://github.com/aarsh21/Qwen4-35B-A3B-DGX-Spark'
	},
	{
		title: 'Hyori Cloud',
		description:
			'A self-hosted application for storing files, organising photos and editing notes together. I run it on my home server.',
		highlights: [
			'File transfers resume from saved checkpoints after an interruption. Version history preserves earlier copies.',
			'The editor shows collaborators’ selections in real time and stores pending changes locally during a connection loss.'
		],
		technologies: ['Rust', 'PostgreSQL', 'React', 'Yjs'],
		href: 'https://github.com/aarsh21/hyori-cloud'
	},
	{
		title: 'Nazorashi',
		description:
			'A Linux launcher that brings native and Windows games from Steam, GOG, Lutris and local drives into one library. I wrote the interface and library engine in Blood.',
		highlights: [
			'Launching Steam titles through the installed client preserves their Proton settings and saved games.',
			'Players can select a Wine version for each game and check ProtonDB compatibility ratings for titles with a Steam ID.'
		],
		technologies: ['Blood', 'Linux', 'Wine', 'Proton'],
		href: 'https://github.com/aarsh21/nazorashi'
	}
];

export const featuredProjectItems: SectionItem[] = projects.slice(0, 3).map((project) => ({
	title: project.title,
	href: project.href,
	meta: project.technologies.slice(0, 3).join(' • '),
	description: project.description
}));
