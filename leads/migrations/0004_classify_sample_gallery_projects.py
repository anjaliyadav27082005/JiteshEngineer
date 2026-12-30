from django.db import migrations


SAMPLE_CATEGORIES = {
    "Living room": "interiors",
    "Interior design": "design",
    "Bedroom interior": "interiors",
    "Home exterior": "construction",
    "Modern home": "interiors",
    "Home finishing": "interiors",
}


def classify_sample_projects(apps, schema_editor):
    GalleryItem = apps.get_model("leads", "GalleryItem")
    for title, category in SAMPLE_CATEGORIES.items():
        GalleryItem.objects.filter(title=title, category="").update(category=category)


def unclassify_sample_projects(apps, schema_editor):
    GalleryItem = apps.get_model("leads", "GalleryItem")
    for title, category in SAMPLE_CATEGORIES.items():
        GalleryItem.objects.filter(title=title, category=category).update(category="")


class Migration(migrations.Migration):
    dependencies = [
        ("leads", "0003_galleryitem_category_galleryitem_description"),
    ]

    operations = [
        migrations.RunPython(classify_sample_projects, unclassify_sample_projects),
    ]
