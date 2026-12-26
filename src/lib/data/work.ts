import type { SectionItem } from '#lib/types/content.ts';

export const workItems: SectionItem[] = [
	{
		title: 'Senpiper Technologies',
		meta: 'MLOps & AI Engineer · Feb 2025 – Present',
		description:
			'I deploy language models on NVIDIA DGX Spark systems and build tools for document search, spreadsheet analysis and report writing.',
		details: [
			'I measure time to first token and generation speed under concurrent requests to identify bottlenecks in model serving.',
			'I developed features for searching documents in Hindi and English, reading spreadsheet tables and exporting editable reports to Word.',
			'I built training and deployment pipelines for computer vision models and served predictions through Python APIs.'
		],
		href: 'https://senpiper.com/'
	},
	{
		title: 'Syself GmbH',
		meta: 'Software Development Intern · Sep 2024 – Jan 2025',
		description:
			'I implemented search across Syself’s documentation and dashboard, reduced documentation load times and improved form validation.',
		href: 'https://syself.com/'
	},
	{
		title: 'Dcycle Design Studio',
		meta: 'Web Development Intern · Jun – Aug 2023',
		description:
			'I built reusable HTML and CSS templates so the design team could publish new pages using consistent layouts.',
		href: 'https://dcycle.design/'
	}
];
