from listings.models import Listing, Booking, Review
import random
from django.core.management.base import BaseCommand
from django_seed import Seed

class Command(BaseCommand):
    help = "Seed the database with listings, bookings, and reviews"

    def handle(self, *args, **kwargs):
        seeder = Seed.seeder()

        # Seed Listings
        seeder.add_entity(Listing, 50, {
            'title': lambda x: seeder.faker.sentence(nb_words=6),
            'description': lambda x: seeder.faker.paragraph(nb_sentences=3),
            'price': lambda x: round(random.uniform(50.0, 500.0), 2),
        })

        # Seed Bookings
        seeder.add_entity(Booking, 100, {
            'listing': lambda x: Listing.objects.order_by('?').first(),
            'user_name': lambda x: seeder.faker.name(),
            'booking_date': lambda x: seeder.faker.date_between(start_date='-1y', end_date='today'),
        })

        # Seed Reviews
        seeder.add_entity(Review, 150, {
            'listing': lambda x: Listing.objects.order_by('?').first(),
            'user_name': lambda x: seeder.faker.name(),
            'rating': lambda x: random.randint(1, 5),
            'comment': lambda x: seeder.faker.paragraph(nb_sentences=2),
        })

        inserted_pks = seeder.execute()
        self.stdout.write(self.style.SUCCESS(f'Successfully seeded database with {len(inserted_pks)} entries.'))
