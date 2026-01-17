"""
Unit tests for the gmail_client module.
"""
import unittest
from unittest.mock import patch, MagicMock, mock_open
from gmail_client import get_gmail_service

class TestGmailClient(unittest.TestCase):
    """
    Test suite for the gmail_client module.
    """
    @patch('gmail_client.InstalledAppFlow.from_client_secrets_file')
    @patch('gmail_client.build')
    @patch('gmail_client.pickle.dump')
    @patch('gmail_client.pickle.load')
    @patch('gmail_client.os.path.exists')
    @patch('builtins.open', new_callable=mock_open)
    def test_get_gmail_service_with_token(self, mock_file, mock_exists, mock_load, mock_dump, mock_build, mock_flow):
        """
        Tests that the get_gmail_service function correctly authenticates and builds the service when a token exists.
        """
        # Arrange
        mock_exists.return_value = True
        mock_creds = MagicMock()
        mock_load.return_value = mock_creds
        mock_build.return_value = "service"

        # Act
        service = get_gmail_service()

        # Assert
        self.assertEqual(service, "service")
        mock_build.assert_called_once_with('gmail', 'v1', credentials=mock_creds)
        mock_file.assert_called_once_with('token.pickle', 'rb')

    @patch('gmail_client.InstalledAppFlow.from_client_secrets_file')
    @patch('gmail_client.build')
    @patch('gmail_client.pickle.dump')
    @patch('gmail_client.os.path.exists')
    @patch('builtins.open', new_callable=mock_open)
    def test_get_gmail_service_no_token(self, mock_file, mock_exists, mock_dump, mock_build, mock_flow):
        """
        Tests that the get_gmail_service function correctly authenticates and builds the service when no token exists.
        """
        # Arrange
        mock_exists.return_value = False
        mock_creds = MagicMock()
        mock_flow.return_value.run_local_server.return_value = mock_creds
        mock_build.return_value = "service"

        # Act
        service = get_gmail_service()

        # Assert
        self.assertEqual(service, "service")
        mock_build.assert_called_once_with('gmail', 'v1', credentials=mock_creds)
        mock_file.assert_called_once_with('token.pickle', 'wb')

if __name__ == '__main__':
    unittest.main()
