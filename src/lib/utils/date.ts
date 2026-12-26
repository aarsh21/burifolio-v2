export function formatDate(dateString: string) {
	return new Date(dateString)
		.toLocaleDateString('en-US', {
			month: 'short',
			day: 'numeric',
			timeZone: 'UTC',
			year: 'numeric'
		})
		.toLowerCase();
}

export function formatDateLong(dateString: string) {
	return new Date(dateString).toLocaleDateString('en-US', {
		timeZone: 'UTC',
		year: 'numeric',
		month: 'long',
		day: 'numeric'
	});
}
