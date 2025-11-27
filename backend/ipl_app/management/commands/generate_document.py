import os
from django.core.management.base import BaseCommand, CommandError

class Command(BaseCommand):
    help = 'Generates a document based on user-provided content.'

    def add_arguments(self, parser):
        parser.add_argument('--filename', type=str, help='The name of the document to be generated.', required=True)
        parser.add_argument('--content', type=str, help='The content of the document.', required=True)

    def handle(self, *args, **options):
        filename = os.path.basename(options['filename'])
        content = options['content']

        docs_dir = 'backend/generated_documents'
        os.makedirs(docs_dir, exist_ok=True)

        safe_filepath = os.path.join(docs_dir, filename)

        try:
            with open(safe_filepath, 'w') as file:
                file.write(content)
            self.stdout.write(self.style.SUCCESS(f'Successfully generated document: {safe_filepath}'))
        except IOError as e:
            raise CommandError(f'Error generating document: {e}')
