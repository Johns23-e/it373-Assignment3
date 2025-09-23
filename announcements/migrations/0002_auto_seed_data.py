from django.db import migrations


def seed_announcements(apps, schema_editor):
    Announcement = apps.get_model('announcements', 'Announcement')
    samples = [
        {
            'title': 'Tree Planting Drive in Tanay',
            'content': 'As Vice President of PYAP Rizal, I led a tree planting drive in Tanay with over 100 youth volunteers participating. We planted native species and coordinated with local DENR representatives to ensure long-term care plans. The activity fostered environmental stewardship and teamwork among members.'
        },
        {
            'title': 'Leadership Training Workshop',
            'content': 'We hosted a one-day leadership training for barangay youth leaders across Rizal. Sessions covered project planning, budgeting, and community engagement. Proud to see our youth stepping up to serve their communities effectively.'
        },
        {
            'title': 'Coastal Cleanup at Laguna Lake',
            'content': 'Partnered with LGUs for a coastal cleanup activity near Laguna Lake. Our members collected plastic waste and learned about proper waste segregation. Thank you to all who joined and supported the cause.'
        },
    ]
    for s in samples:
        Announcement.objects.get_or_create(title=s['title'], defaults={'content': s['content']})


def unseed_announcements(apps, schema_editor):
    Announcement = apps.get_model('announcements', 'Announcement')
    titles = [
        'Tree Planting Drive in Tanay',
        'Leadership Training Workshop',
        'Coastal Cleanup at Laguna Lake',
    ]
    Announcement.objects.filter(title__in=titles).delete()


class Migration(migrations.Migration):
    dependencies = [
        ('announcements', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(seed_announcements, reverse_code=unseed_announcements),
    ]


