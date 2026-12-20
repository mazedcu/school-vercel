from django.db import migrations, models
import finance.models


class Migration(migrations.Migration):

    dependencies = [
        ('finance', '0006_invoice_fee_month'),
    ]

    operations = [
        migrations.AlterField(
            model_name='invoice',
            name='issued_date',
            field=models.DateField(db_index=True, default=finance.models.school_today, help_text='Invoice date shown on the printed invoice. Defaults to today; can be set to any date.'),
        ),
    ]
