from django.db import migrations
from django.db import models


class Migration(migrations.Migration):
    # Depends on both existing leaf migrations so it also resolves the
    # 0089/0090 branch conflict (they touch unrelated fields).
    dependencies = [
        ("questionnaire", "0089_remove_answers_willing_to_contribute"),
        ("questionnaire", "0090_remove_council_tax_and_free_school_meals"),
    ]

    operations = [
        migrations.AddField(
            model_name="answers",
            name="repair_damp_mould",
            field=models.BooleanField(
                blank=True, null=True, verbose_name="Property has damp or mould"
            ),
        ),
        migrations.AddField(
            model_name="answers",
            name="repair_roof",
            field=models.BooleanField(
                blank=True,
                null=True,
                verbose_name="Property has a leaking or damaged roof",
            ),
        ),
        migrations.AddField(
            model_name="answers",
            name="repair_windows_doors",
            field=models.BooleanField(
                blank=True,
                null=True,
                verbose_name="Property has broken, rotten or draughty windows or doors",
            ),
        ),
        migrations.AddField(
            model_name="answers",
            name="repair_heating",
            field=models.BooleanField(
                blank=True,
                null=True,
                verbose_name="Heating or hot water is not working properly",
            ),
        ),
        migrations.AddField(
            model_name="answers",
            name="repair_electrics",
            field=models.BooleanField(
                blank=True,
                null=True,
                verbose_name="Property has unsafe or outdated electrics",
            ),
        ),
        migrations.AddField(
            model_name="answers",
            name="repair_walls",
            field=models.BooleanField(
                blank=True,
                null=True,
                verbose_name="Property has cracked walls, damaged render or brickwork",
            ),
        ),
        migrations.AddField(
            model_name="answers",
            name="repair_gutters_drainage",
            field=models.BooleanField(
                blank=True,
                null=True,
                verbose_name="Property has blocked or broken gutters, downpipes or drains",
            ),
        ),
        migrations.AddField(
            model_name="answers",
            name="repair_comments",
            field=models.CharField(
                blank=True,
                max_length=400,
                null=True,
                verbose_name="User's input on other repair issues",
            ),
        ),
        migrations.AddField(
            model_name="answers",
            name="damp_mould_severity",
            field=models.CharField(
                blank=True,
                choices=[
                    (
                        "Minor",
                        "Minor - small patches or condensation that can be wiped away",
                    ),
                    (
                        "Moderate",
                        "Moderate - keeps coming back, or affects one or two rooms",
                    ),
                    (
                        "Severe",
                        "Severe - affects several rooms, damages walls or belongings, "
                        "or is affecting someone's health",
                    ),
                ],
                max_length=20,
                null=True,
                verbose_name="Severity of damp or mould",
            ),
        ),
    ]
