import { PUBLIC_SITE_URL } from '$app/env/public';

import type { SocialLink } from '#lib/types/content.ts';

export const siteConfig = {
	name: 'Aarsh Padia',
	shortName: 'Aarsh',
	description:
		'Aarsh Padia, an AI engineer in Rajkot. I work on local inference at Senpiper and build open source software for the gym, gaming and my Linux desktop.',
	url: PUBLIC_SITE_URL,
	location: 'Rajkot, Gujarat, India',
	email: 'aarshpersonal@proton.me',
	currentRole: 'MLOps & AI engineer at Senpiper Technologies',
	avatar: '/profile.jpg',
	github: 'https://github.com/aarsh21',
	linkedin: 'https://www.linkedin.com/in/aarshpadia21/',
	x: 'https://x.com/buhhfps',
	twitch: 'https://twitch.tv/buhhfps',
	youtube: 'https://www.youtube.com/@aaisuuuu',
	meeting: 'https://cal.com/aarsh.hyorinmaru.me/30min?overlayCalendar=true',
	resume: 'https://drive.google.com/uc?export=download&id=11OOFNEjwML-2tdqofzNmMlmquTaYNOaY'
} as const;

export const homeBlurb =
	'23 y/o CS graduate from Rajkot, Gujarat. Building things, playing games, and ricing Arch Linux. This is my corner of the internet.';

export const socialLinks: SocialLink[] = [
	{ title: 'email', href: `mailto:${siteConfig.email}` },
	{ title: 'github', href: siteConfig.github },
	{ title: 'linkedin', href: siteConfig.linkedin },
	{ title: 'x', href: siteConfig.x },
	{ title: 'meeting', href: siteConfig.meeting },
	{ title: 'twitch', href: siteConfig.twitch },
	{ title: 'youtube', href: siteConfig.youtube }
];

export const aboutContent = {
	story: [
		'I’m a computer science graduate based in Rajkot. I started my career in web development. At Dcycle and Syself, I worked on page templates, documentation search and form validation.',
		'At Senpiper, I work on both model serving and the applications that use those models. One focus is keeping response times predictable when several people query long documents on the same machine.'
	],
	interests: [
		'I run a home server for file storage, collaborative notes and media. I built a mobile interface in English and Gujarati so my family can choose a film on a phone and watch it on the TV through Jellyfin.',
		'I also build open source tools for Linux and Android. My recent projects include a game launcher and a training log with support for Indian foods and serving sizes.'
	],
	stack: [
		'Python',
		'Go',
		'Rust',
		'TypeScript',
		'Kotlin',
		'React',
		'Svelte',
		'PostgreSQL',
		'vLLM',
		'Docker',
		'Arch Linux'
	]
} as const;
