"""
Unit tests for the pub_sub_listener module.
"""
import unittest
from unittest.mock import patch, MagicMock
from pub_sub_listener import callback, process_message

class TestPubSubListener(unittest.TestCase):
    """
    Test suite for the pub_sub_listener module.
    """
    @patch('pub_sub_listener.gmail_service')
    def test_callback(self, mock_gmail_service):
        """
        Tests that the callback function correctly processes a Pub/Sub message.
        """
        # Arrange
        message = MagicMock()
        message.data = b'{"historyId": "12345"}'
        mock_gmail_service.users.return_value.history.return_value.list.return_value.execute.return_value = {
            'history': [{
                'messagesAdded': [{
                    'message': {
                        'id': 'abcde'
                    }
                }]
            }]
        }
        mock_gmail_service.users.return_value.messages.return_value.get.return_value.execute.return_value = {
            'payload': {
                'headers': [
                    {'name': 'Subject', 'value': 'Test Subject'},
                    {'name': 'From', 'value': 'sender@example.com'},
                    {'name': 'To', 'value': 'recipient@example.com'}
                ]
            }
        }

        # Act
        callback(message)

        # Assert
        message.ack.assert_called_once()
        mock_gmail_service.users.return_value.history.return_value.list.assert_called_once_with(
            userId='me', startHistoryId='12345'
        )
        mock_gmail_service.users.return_value.messages.return_value.get.assert_called_once_with(
            userId='me', id='abcde'
        )

    @patch('pub_sub_listener.cp.info')
    def test_process_message(self, mock_info):
        """
        Tests that the process_message function correctly extracts and prints message details.
        """
        # Arrange
        msg = {
            'payload': {
                'headers': [
                    {'name': 'Subject', 'value': 'Test Subject'},
                    {'name': 'From', 'value': 'sender@example.com'},
                    {'name': 'To', 'value': 'recipient@example.com'}
                ],
                'parts': [{
                    'body': {
                        'data': 'SGVsbG8gd29ybGQ=' # "Hello world" in base64
                    },
                    'filename': 'test.txt'
                }]
            }
        }

        # Act
        process_message(msg)

        # Assert
        mock_info.assert_any_call('From: sender@example.com')
        mock_info.assert_any_call('To: recipient@example.com')
        mock_info.assert_any_call('Subject: Test Subject')
        mock_info.assert_any_call('Body: Hello world...')
        mock_info.assert_any_call('Attachment: test.txt')

if __name__ == '__main__':
    unittest.main()
