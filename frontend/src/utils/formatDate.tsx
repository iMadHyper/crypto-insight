export function formatDateTime(value: string): string {
    if (!value) return '';

    const date = new Date(value);

    const formatted = date.toLocaleString('en-US', {
        month: 'short',
        day: '2-digit',
        hour: '2-digit',
        minute: '2-digit',
        hour12: false,
        timeZone: 'UTC'
    });

    return formatted;
}