# Copyright 2026 The Wazo Authors  (see the AUTHORS file)
# SPDX-License-Identifier: GPL-3.0-or-later

from unittest.mock import Mock

from hamcrest import assert_that, equal_to
from wazo_lib_rest_client.tests.command import RESTCommandTestCase

from ..applications import ApplicationsCommand


class TestApplications(RESTCommandTestCase):
    Command = ApplicationsCommand

    def test_get_with_tenant_uuid(self):
        application_uuid = 'application-uuid'
        tenant_uuid = 'tenant-uuid'
        response_body = {'uuid': application_uuid}
        self.session.get.return_value = self.new_response(200, json=response_body)

        result = self.command.get(application_uuid, tenant_uuid=tenant_uuid)

        self.session.get.assert_called_once_with(
            self.client.url('applications', application_uuid),
            headers={
                'Accept': 'application/json',
                'Wazo-Tenant': tenant_uuid,
            },
        )
        assert_that(result, equal_to(response_body))

    def test_make_call_with_tenant_uuid(self):
        application_uuid = 'application-uuid'
        tenant_uuid = 'tenant-uuid'
        call = {'context': 'default', 'exten': '1000'}
        response_body = {'id': 'call-id'}
        self.session.post.return_value = self.new_response(201, json=response_body)

        result = self.command.make_call(
            application_uuid,
            call,
            tenant_uuid=tenant_uuid,
        )

        self.session.post.assert_called_once_with(
            self.client.url('applications', application_uuid, 'calls'),
            json=call,
            headers={
                'Accept': 'application/json',
                'Wazo-Tenant': tenant_uuid,
            },
        )
        assert_that(result, equal_to(response_body))

    def test_update_snoop_with_tenant_uuid(self):
        application_uuid = 'application-uuid'
        snoop_uuid = 'snoop-uuid'
        tenant_uuid = 'tenant-uuid'
        snoop = {'whisper_mode': 'both'}
        self.session.put.return_value = self.new_response(204)

        self.command.update_snoop(
            application_uuid,
            snoop_uuid,
            snoop,
            tenant_uuid=tenant_uuid,
        )

        self.session.put.assert_called_once_with(
            self.client.url(
                'applications',
                application_uuid,
                'snoops',
                snoop_uuid,
            ),
            json=snoop,
            headers={
                'Accept': 'application/json',
                'Wazo-Tenant': tenant_uuid,
            },
        )

    def test_delete_snoop_with_tenant_uuid(self):
        application_uuid = 'application-uuid'
        snoop_uuid = 'snoop-uuid'
        tenant_uuid = 'tenant-uuid'
        self.session.delete.return_value = self.new_response(204)

        self.command.delete_snoop(
            application_uuid,
            snoop_uuid,
            tenant_uuid=tenant_uuid,
        )

        self.session.delete.assert_called_once_with(
            self.client.url(
                'applications',
                application_uuid,
                'snoops',
                snoop_uuid,
            ),
            headers={
                'Accept': 'application/json',
                'Wazo-Tenant': tenant_uuid,
            },
        )

    def test_snoops(self):
        application_uuid = 'application-uuid'
        call_id = 'call-id'
        snoop = {
            'snooping_call_id': 'snooping-call-id',
            'whisper_mode': 'both',
        }
        response_body = {'uuid': 'snoop-uuid', **snoop}
        self.session.post.return_value = self.new_response(201, json=response_body)
        self.command.raise_from_response = Mock()

        result = self.command.snoops(application_uuid, call_id, snoop)

        self.command.raise_from_response.assert_not_called()
        self.session.post.assert_called_once_with(
            self.client.url(
                'applications', application_uuid, 'calls', call_id, 'snoops'
            ),
            json=snoop,
            headers={'Accept': 'application/json'},
        )
        assert_that(result, equal_to(response_body))

    def test_snoops_with_tenant_uuid(self):
        application_uuid = 'application-uuid'
        call_id = 'call-id'
        tenant_uuid = 'tenant-uuid'
        snoop = {
            'snooping_call_id': 'snooping-call-id',
            'whisper_mode': 'both',
        }
        response_body = {'uuid': 'snoop-uuid', **snoop}
        self.session.post.return_value = self.new_response(201, json=response_body)

        result = self.command.snoops(
            application_uuid,
            call_id,
            snoop,
            tenant_uuid=tenant_uuid,
        )

        self.session.post.assert_called_once_with(
            self.client.url(
                'applications',
                application_uuid,
                'calls',
                call_id,
                'snoops',
            ),
            json=snoop,
            headers={
                'Accept': 'application/json',
                'Wazo-Tenant': tenant_uuid,
            },
        )
        assert_that(result, equal_to(response_body))
