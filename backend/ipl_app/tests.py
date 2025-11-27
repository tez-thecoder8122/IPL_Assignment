import os
from django.core.management import call_command
from django.test import TestCase
from django.core.management.base import CommandError

class GenerateDocumentCommandTest(TestCase):

    def setUp(self):
        self.docs_dir = 'backend/generated_documents'
        os.makedirs(self.docs_dir, exist_ok=True)

    def tearDown(self):
        for item in os.listdir(self.docs_dir):
            item_path = os.path.join(self.docs_dir, item)
            if os.path.isfile(item_path):
                os.remove(item_path)

    def test_generate_document_success(self):
        filename = 'test_document.txt'
        content = 'This is a test.'

        call_command('generate_document', filename=filename, content=content)

        filepath = os.path.join(self.docs_dir, filename)
        self.assertTrue(os.path.exists(filepath))

        with open(filepath, 'r') as file:
            self.assertEqual(file.read(), content)

    def test_generate_document_no_filename(self):
        with self.assertRaises(CommandError):
            call_command('generate_document', content='test')

    def test_generate_document_no_content(self):
        with self.assertRaises(CommandError):
            call_command('generate_document', filename='test.txt')

    def test_path_traversal_prevention(self):
        filename = '../test_document.txt'
        content = 'This is a test.'

        call_command('generate_document', filename=filename, content=content)

        # The file should be created in the docs_dir, not the parent directory
        self.assertFalse(os.path.exists(filename))

        sanitized_filename = os.path.basename(filename)
        filepath = os.path.join(self.docs_dir, sanitized_filename)
        self.assertTrue(os.path.exists(filepath))
