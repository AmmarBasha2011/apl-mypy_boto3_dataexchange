"""مولّد تلقائياً — مكتبة mypy_boto3_dataexchange لـ APL.

مكتبة mypy_boto3_dataexchange للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mypy_boto3_dataexchange، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MYPY_BOTO3_DATAEXCHANGE_FUNCS = {
    "مكتبة_باجيناتور_قائمة_بيانات_جرانتس_باجيناتور": "mypy_boto3_dataexchange.paginator.ListDataGrantsPaginator",
    "مكتبة_باجيناتور_قائمة_بيانات_جرانتس_باجيناتور_باجينات": "mypy_boto3_dataexchange.paginator.ListDataGrantsPaginator.paginate",
    "مكتبة_باجيناتور_قائمة_بيانات_سيتس_باجيناتور": "mypy_boto3_dataexchange.paginator.ListDataSetsPaginator",
    "مكتبة_باجيناتور_قائمة_بيانات_سيتس_باجيناتور_باجينات": "mypy_boto3_dataexchange.paginator.ListDataSetsPaginator.paginate",
    "مكتبة_باجيناتور_قائمة_بيانات_ضبط_ريفيسيونس_باجيناتور": "mypy_boto3_dataexchange.paginator.ListDataSetRevisionsPaginator",
    "مكتبة_باجيناتور_قائمة_بيانات_ضبط_ريفيسيونس_باجيناتور_باجينات": "mypy_boto3_dataexchange.paginator.ListDataSetRevisionsPaginator.paginate",
    "مكتبة_باجيناتور_قائمة_جوبس_باجيناتور": "mypy_boto3_dataexchange.paginator.ListJobsPaginator",
    "مكتبة_باجيناتور_قائمة_جوبس_باجيناتور_باجينات": "mypy_boto3_dataexchange.paginator.ListJobsPaginator.paginate",
    "مكتبة_باجيناتور_قائمة_ريسيفيد_بيانات_جرانتس_باجيناتور": "mypy_boto3_dataexchange.paginator.ListReceivedDataGrantsPaginator",
    "مكتبة_باجيناتور_قائمة_ريسيفيد_بيانات_جرانتس_باجيناتور_باجينات": "mypy_boto3_dataexchange.paginator.ListReceivedDataGrantsPaginator.paginate",
    "مكتبة_باجيناتور_قائمة_ريفيسيون_اسيتس_باجيناتور": "mypy_boto3_dataexchange.paginator.ListRevisionAssetsPaginator",
    "مكتبة_باجيناتور_قائمة_ريفيسيون_اسيتس_باجيناتور_باجينات": "mypy_boto3_dataexchange.paginator.ListRevisionAssetsPaginator.paginate",
    "مكتبة_باجيناتور_قائمة_يفينت_اكتيونس_باجيناتور": "mypy_boto3_dataexchange.paginator.ListEventActionsPaginator",
    "مكتبة_باجيناتور_قائمة_يفينت_اكتيونس_باجيناتور_باجينات": "mypy_boto3_dataexchange.paginator.ListEventActionsPaginator.paginate",
    "مكتبة_كلينت_بيانات_يكستشانج_كلينت": "mypy_boto3_dataexchange.client.DataExchangeClient",
    "مكتبة_كلينت_بيانات_يكستشانج_كلينت_إنشاء_بيانات_جرانت": "mypy_boto3_dataexchange.client.DataExchangeClient.create_data_grant",
    "مكتبة_كلينت_بيانات_يكستشانج_كلينت_إنشاء_بيانات_ضبط": "mypy_boto3_dataexchange.client.DataExchangeClient.create_data_set",
    "مكتبة_كلينت_بيانات_يكستشانج_كلينت_إنشاء_جوب": "mypy_boto3_dataexchange.client.DataExchangeClient.create_job",
    "مكتبة_كلينت_بيانات_يكستشانج_كلينت_إنشاء_ريفيسيون": "mypy_boto3_dataexchange.client.DataExchangeClient.create_revision",
    "مكتبة_كلينت_بيانات_يكستشانج_كلينت_إنشاء_يفينت_اكتيون": "mypy_boto3_dataexchange.client.DataExchangeClient.create_event_action",
    "مكتبة_كلينت_بيانات_يكستشانج_كلينت_احذف_اسيت": "mypy_boto3_dataexchange.client.DataExchangeClient.delete_asset",
    "مكتبة_كلينت_بيانات_يكستشانج_كلينت_احذف_بيانات_جرانت": "mypy_boto3_dataexchange.client.DataExchangeClient.delete_data_grant",
    "مكتبة_كلينت_بيانات_يكستشانج_كلينت_احذف_بيانات_ضبط": "mypy_boto3_dataexchange.client.DataExchangeClient.delete_data_set",
    "مكتبة_كلينت_بيانات_يكستشانج_كلينت_احذف_ريفيسيون": "mypy_boto3_dataexchange.client.DataExchangeClient.delete_revision",
    "مكتبة_كلينت_بيانات_يكستشانج_كلينت_احذف_يفينت_اكتيون": "mypy_boto3_dataexchange.client.DataExchangeClient.delete_event_action",
    "مكتبة_كلينت_بيانات_يكستشانج_كلينت_اكسيبت_بيانات_جرانت": "mypy_boto3_dataexchange.client.DataExchangeClient.accept_data_grant",
    "مكتبة_كلينت_بيانات_يكستشانج_كلينت_بدء_جوب": "mypy_boto3_dataexchange.client.DataExchangeClient.start_job",
    "مكتبة_كلينت_بيانات_يكستشانج_كلينت_تاج_ريساورك": "mypy_boto3_dataexchange.client.DataExchangeClient.tag_resource",
    "مكتبة_كلينت_بيانات_يكستشانج_كلينت_جلب_اسيت": "mypy_boto3_dataexchange.client.DataExchangeClient.get_asset",
    "مكتبة_كلينت_بيانات_يكستشانج_كلينت_جلب_باجيناتور": "mypy_boto3_dataexchange.client.DataExchangeClient.get_paginator",
    "مكتبة_كلينت_بيانات_يكستشانج_كلينت_جلب_بيانات_جرانت": "mypy_boto3_dataexchange.client.DataExchangeClient.get_data_grant",
    "مكتبة_كلينت_بيانات_يكستشانج_كلينت_جلب_بيانات_ضبط": "mypy_boto3_dataexchange.client.DataExchangeClient.get_data_set",
    "مكتبة_كلينت_بيانات_يكستشانج_كلينت_جلب_جوب": "mypy_boto3_dataexchange.client.DataExchangeClient.get_job",
    "مكتبة_كلينت_بيانات_يكستشانج_كلينت_جلب_ريسيفيد_بيانات_جرانت": "mypy_boto3_dataexchange.client.DataExchangeClient.get_received_data_grant",
    "مكتبة_كلينت_بيانات_يكستشانج_كلينت_جلب_ريفيسيون": "mypy_boto3_dataexchange.client.DataExchangeClient.get_revision",
    "مكتبة_كلينت_بيانات_يكستشانج_كلينت_جلب_يفينت_اكتيون": "mypy_boto3_dataexchange.client.DataExchangeClient.get_event_action",
    "مكتبة_كلينت_بيانات_يكستشانج_كلينت_جينيرات_بريسيجنيد_ورل": "mypy_boto3_dataexchange.client.DataExchangeClient.generate_presigned_url",
    "مكتبة_كلينت_بيانات_يكستشانج_كلينت_حدّث_اسيت": "mypy_boto3_dataexchange.client.DataExchangeClient.update_asset",
    "مكتبة_كلينت_بيانات_يكستشانج_كلينت_حدّث_بيانات_ضبط": "mypy_boto3_dataexchange.client.DataExchangeClient.update_data_set",
    "مكتبة_كلينت_بيانات_يكستشانج_كلينت_حدّث_ريفيسيون": "mypy_boto3_dataexchange.client.DataExchangeClient.update_revision",
    "مكتبة_كلينت_بيانات_يكستشانج_كلينت_حدّث_يفينت_اكتيون": "mypy_boto3_dataexchange.client.DataExchangeClient.update_event_action",
    "مكتبة_كلينت_بيانات_يكستشانج_كلينت_ريفوك_ريفيسيون": "mypy_boto3_dataexchange.client.DataExchangeClient.revoke_revision",
    "مكتبة_كلينت_بيانات_يكستشانج_كلينت_سيند_ابي_اسيت": "mypy_boto3_dataexchange.client.DataExchangeClient.send_api_asset",
    "مكتبة_كلينت_بيانات_يكستشانج_كلينت_سيند_بيانات_ضبط_نوتيفيكاتيون": "mypy_boto3_dataexchange.client.DataExchangeClient.send_data_set_notification",
    "مكتبة_كلينت_بيانات_يكستشانج_كلينت_قائمة_بيانات_جرانتس": "mypy_boto3_dataexchange.client.DataExchangeClient.list_data_grants",
    "مكتبة_كلينت_بيانات_يكستشانج_كلينت_قائمة_بيانات_سيتس": "mypy_boto3_dataexchange.client.DataExchangeClient.list_data_sets",
    "مكتبة_كلينت_بيانات_يكستشانج_كلينت_قائمة_بيانات_ضبط_ريفيسيونس": "mypy_boto3_dataexchange.client.DataExchangeClient.list_data_set_revisions",
    "مكتبة_كلينت_بيانات_يكستشانج_كلينت_قائمة_تاجس_فور_ريساورك": "mypy_boto3_dataexchange.client.DataExchangeClient.list_tags_for_resource",
    "مكتبة_كلينت_بيانات_يكستشانج_كلينت_قائمة_جوبس": "mypy_boto3_dataexchange.client.DataExchangeClient.list_jobs",
    "مكتبة_كلينت_بيانات_يكستشانج_كلينت_قائمة_ريسيفيد_بيانات_جرانتس": "mypy_boto3_dataexchange.client.DataExchangeClient.list_received_data_grants",
    "مكتبة_كلينت_بيانات_يكستشانج_كلينت_قائمة_ريفيسيون_اسيتس": "mypy_boto3_dataexchange.client.DataExchangeClient.list_revision_assets",
    "مكتبة_كلينت_بيانات_يكستشانج_كلينت_قائمة_يفينت_اكتيونس": "mypy_boto3_dataexchange.client.DataExchangeClient.list_event_actions",
    "مكتبة_كلينت_بيانات_يكستشانج_كلينت_كان_باجينات": "mypy_boto3_dataexchange.client.DataExchangeClient.can_paginate",
    "مكتبة_كلينت_بيانات_يكستشانج_كلينت_كانسيل_جوب": "mypy_boto3_dataexchange.client.DataExchangeClient.cancel_job",
    "مكتبة_كلينت_بيانات_يكستشانج_كلينت_ونتاج_ريساورك": "mypy_boto3_dataexchange.client.DataExchangeClient.untag_resource",
    "مكتبة_كلينت_يكسيبتيونس": "mypy_boto3_dataexchange.client.Exceptions",
    "مكتبة_نوع_ديفس_LF_تاج_اوتبوت_نوع_ديف": "mypy_boto3_dataexchange.type_defs.LFTagOutputTypeDef",
    "مكتبة_نوع_ديفس_LF_تاج_بوليسي_ديتيلس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.LFTagPolicyDetailsTypeDef",
    "مكتبة_نوع_ديفس_LF_تاج_نوع_ديف": "mypy_boto3_dataexchange.type_defs.LFTagTypeDef",
    "مكتبة_نوع_ديفس_LF_ريساورك_ديتيلس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.LFResourceDetailsTypeDef",
    "مكتبة_نوع_ديفس_S_3_بيانات_اكسيس_اسيت_ساورك_ينتري_اوتبوت_نوع_ديف": "mypy_boto3_dataexchange.type_defs.S3DataAccessAssetSourceEntryOutputTypeDef",
    "مكتبة_نوع_ديفس_S_3_بيانات_اكسيس_اسيت_ساورك_ينتري_نوع_ديف": "mypy_boto3_dataexchange.type_defs.S3DataAccessAssetSourceEntryTypeDef",
    "مكتبة_نوع_ديفس_S_3_بيانات_اكسيس_اسيت_نوع_ديف": "mypy_boto3_dataexchange.type_defs.S3DataAccessAssetTypeDef",
    "مكتبة_نوع_ديفس_S_3_بيانات_اكسيس_ديتيلس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.S3DataAccessDetailsTypeDef",
    "مكتبة_نوع_ديفس_S_3_سنابشوت_اسيت_نوع_ديف": "mypy_boto3_dataexchange.type_defs.S3SnapshotAssetTypeDef",
    "مكتبة_نوع_ديفس_إنشاء_S_3_بيانات_اكسيس_فروم_S_3_بوكيت_ريسبونس_ديتيلس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.CreateS3DataAccessFromS3BucketResponseDetailsTypeDef",
    "مكتبة_نوع_ديفس_إنشاء_S_3_بيانات_اكسيس_فروم_S_3_بوكيت_ريكويست_ديتيلس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.CreateS3DataAccessFromS3BucketRequestDetailsTypeDef",
    "مكتبة_نوع_ديفس_إنشاء_بيانات_جرانت_ريسبونس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.CreateDataGrantResponseTypeDef",
    "مكتبة_نوع_ديفس_إنشاء_بيانات_جرانت_ريكويست_نوع_ديف": "mypy_boto3_dataexchange.type_defs.CreateDataGrantRequestTypeDef",
    "مكتبة_نوع_ديفس_إنشاء_بيانات_ضبط_ريسبونس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.CreateDataSetResponseTypeDef",
    "مكتبة_نوع_ديفس_إنشاء_بيانات_ضبط_ريكويست_نوع_ديف": "mypy_boto3_dataexchange.type_defs.CreateDataSetRequestTypeDef",
    "مكتبة_نوع_ديفس_إنشاء_جوب_ريسبونس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.CreateJobResponseTypeDef",
    "مكتبة_نوع_ديفس_إنشاء_جوب_ريكويست_نوع_ديف": "mypy_boto3_dataexchange.type_defs.CreateJobRequestTypeDef",
    "مكتبة_نوع_ديفس_إنشاء_ريفيسيون_ريسبونس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.CreateRevisionResponseTypeDef",
    "مكتبة_نوع_ديفس_إنشاء_ريفيسيون_ريكويست_نوع_ديف": "mypy_boto3_dataexchange.type_defs.CreateRevisionRequestTypeDef",
    "مكتبة_نوع_ديفس_إنشاء_يفينت_اكتيون_ريسبونس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.CreateEventActionResponseTypeDef",
    "مكتبة_نوع_ديفس_إنشاء_يفينت_اكتيون_ريكويست_نوع_ديف": "mypy_boto3_dataexchange.type_defs.CreateEventActionRequestTypeDef",
    "مكتبة_نوع_ديفس_ابي_جاتيوي_ابي_اسيت_نوع_ديف": "mypy_boto3_dataexchange.type_defs.ApiGatewayApiAssetTypeDef",
    "مكتبة_نوع_ديفس_احذف_اسيت_ريكويست_نوع_ديف": "mypy_boto3_dataexchange.type_defs.DeleteAssetRequestTypeDef",
    "مكتبة_نوع_ديفس_احذف_بيانات_جرانت_ريكويست_نوع_ديف": "mypy_boto3_dataexchange.type_defs.DeleteDataGrantRequestTypeDef",
    "مكتبة_نوع_ديفس_احذف_بيانات_ضبط_ريكويست_نوع_ديف": "mypy_boto3_dataexchange.type_defs.DeleteDataSetRequestTypeDef",
    "مكتبة_نوع_ديفس_احذف_ريفيسيون_ريكويست_نوع_ديف": "mypy_boto3_dataexchange.type_defs.DeleteRevisionRequestTypeDef",
    "مكتبة_نوع_ديفس_احذف_يفينت_اكتيون_ريكويست_نوع_ديف": "mypy_boto3_dataexchange.type_defs.DeleteEventActionRequestTypeDef",
    "مكتبة_نوع_ديفس_اسيت_ديتيلس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.AssetDetailsTypeDef",
    "مكتبة_نوع_ديفس_اسيت_ديستيناتيون_ينتري_نوع_ديف": "mypy_boto3_dataexchange.type_defs.AssetDestinationEntryTypeDef",
    "مكتبة_نوع_ديفس_اسيت_ساورك_ينتري_نوع_ديف": "mypy_boto3_dataexchange.type_defs.AssetSourceEntryTypeDef",
    "مكتبة_نوع_ديفس_اسيت_كونفيجوراتيون_اوتبوت_نوع_ديف": "mypy_boto3_dataexchange.type_defs.AssetConfigurationOutputTypeDef",
    "مكتبة_نوع_ديفس_اسيت_كونفيجوراتيون_نوع_ديف": "mypy_boto3_dataexchange.type_defs.AssetConfigurationTypeDef",
    "مكتبة_نوع_ديفس_اسيت_ينتري_نوع_ديف": "mypy_boto3_dataexchange.type_defs.AssetEntryTypeDef",
    "مكتبة_نوع_ديفس_اكتيون_نوع_ديف": "mypy_boto3_dataexchange.type_defs.ActionTypeDef",
    "مكتبة_نوع_ديفس_اكسيبت_بيانات_جرانت_ريسبونس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.AcceptDataGrantResponseTypeDef",
    "مكتبة_نوع_ديفس_اكسيبت_بيانات_جرانت_ريكويست_نوع_ديف": "mypy_boto3_dataexchange.type_defs.AcceptDataGrantRequestTypeDef",
    "مكتبة_نوع_ديفس_اوتو_يكسبورت_ريفيسيون_إلى_S_3_ريكويست_ديتيلس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.AutoExportRevisionToS3RequestDetailsTypeDef",
    "مكتبة_نوع_ديفس_اوتو_يكسبورت_ريفيسيون_ديستيناتيون_ينتري_نوع_ديف": "mypy_boto3_dataexchange.type_defs.AutoExportRevisionDestinationEntryTypeDef",
    "مكتبة_نوع_ديفس_باجيناتور_إعداد_نوع_ديف": "mypy_boto3_dataexchange.type_defs.PaginatorConfigTypeDef",
    "مكتبة_نوع_ديفس_بدء_جوب_ريكويست_نوع_ديف": "mypy_boto3_dataexchange.type_defs.StartJobRequestTypeDef",
    "مكتبة_نوع_ديفس_بيانات_جرانت_سوماري_ينتري_نوع_ديف": "mypy_boto3_dataexchange.type_defs.DataGrantSummaryEntryTypeDef",
    "مكتبة_نوع_ديفس_بيانات_حدّث_ريكويست_ديتيلس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.DataUpdateRequestDetailsTypeDef",
    "مكتبة_نوع_ديفس_بيانات_ضبط_ينتري_نوع_ديف": "mypy_boto3_dataexchange.type_defs.DataSetEntryTypeDef",
    "مكتبة_نوع_ديفس_تابل_LF_تاج_بوليسي_اند_بيرميسيونس_اوتبوت_نوع_ديف": "mypy_boto3_dataexchange.type_defs.TableLFTagPolicyAndPermissionsOutputTypeDef",
    "مكتبة_نوع_ديفس_تابل_LF_تاج_بوليسي_اند_بيرميسيونس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.TableLFTagPolicyAndPermissionsTypeDef",
    "مكتبة_نوع_ديفس_تابل_LF_تاج_بوليسي_نوع_ديف": "mypy_boto3_dataexchange.type_defs.TableLFTagPolicyTypeDef",
    "مكتبة_نوع_ديفس_تاج_ريساورك_ريكويست_نوع_ديف": "mypy_boto3_dataexchange.type_defs.TagResourceRequestTypeDef",
    "مكتبة_نوع_ديفس_تاج_نوع_ديف": "mypy_boto3_dataexchange.type_defs.TagTypeDef",
    "مكتبة_نوع_ديفس_جلب_اسيت_ريسبونس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.GetAssetResponseTypeDef",
    "مكتبة_نوع_ديفس_جلب_اسيت_ريكويست_نوع_ديف": "mypy_boto3_dataexchange.type_defs.GetAssetRequestTypeDef",
    "مكتبة_نوع_ديفس_جلب_بيانات_جرانت_ريسبونس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.GetDataGrantResponseTypeDef",
    "مكتبة_نوع_ديفس_جلب_بيانات_جرانت_ريكويست_نوع_ديف": "mypy_boto3_dataexchange.type_defs.GetDataGrantRequestTypeDef",
    "مكتبة_نوع_ديفس_جلب_بيانات_ضبط_ريسبونس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.GetDataSetResponseTypeDef",
    "مكتبة_نوع_ديفس_جلب_بيانات_ضبط_ريكويست_نوع_ديف": "mypy_boto3_dataexchange.type_defs.GetDataSetRequestTypeDef",
    "مكتبة_نوع_ديفس_جلب_جوب_ريسبونس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.GetJobResponseTypeDef",
    "مكتبة_نوع_ديفس_جلب_جوب_ريكويست_نوع_ديف": "mypy_boto3_dataexchange.type_defs.GetJobRequestTypeDef",
    "مكتبة_نوع_ديفس_جلب_ريسيفيد_بيانات_جرانت_ريسبونس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.GetReceivedDataGrantResponseTypeDef",
    "مكتبة_نوع_ديفس_جلب_ريسيفيد_بيانات_جرانت_ريكويست_نوع_ديف": "mypy_boto3_dataexchange.type_defs.GetReceivedDataGrantRequestTypeDef",
    "مكتبة_نوع_ديفس_جلب_ريفيسيون_ريسبونس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.GetRevisionResponseTypeDef",
    "مكتبة_نوع_ديفس_جلب_ريفيسيون_ريكويست_نوع_ديف": "mypy_boto3_dataexchange.type_defs.GetRevisionRequestTypeDef",
    "مكتبة_نوع_ديفس_جلب_يفينت_اكتيون_ريسبونس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.GetEventActionResponseTypeDef",
    "مكتبة_نوع_ديفس_جلب_يفينت_اكتيون_ريكويست_نوع_ديف": "mypy_boto3_dataexchange.type_defs.GetEventActionRequestTypeDef",
    "مكتبة_نوع_ديفس_جوب_خطأ_نوع_ديف": "mypy_boto3_dataexchange.type_defs.JobErrorTypeDef",
    "مكتبة_نوع_ديفس_جوب_ينتري_نوع_ديف": "mypy_boto3_dataexchange.type_defs.JobEntryTypeDef",
    "مكتبة_نوع_ديفس_حدّث_اسيت_ريسبونس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.UpdateAssetResponseTypeDef",
    "مكتبة_نوع_ديفس_حدّث_اسيت_ريكويست_نوع_ديف": "mypy_boto3_dataexchange.type_defs.UpdateAssetRequestTypeDef",
    "مكتبة_نوع_ديفس_حدّث_بيانات_ضبط_ريسبونس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.UpdateDataSetResponseTypeDef",
    "مكتبة_نوع_ديفس_حدّث_بيانات_ضبط_ريكويست_نوع_ديف": "mypy_boto3_dataexchange.type_defs.UpdateDataSetRequestTypeDef",
    "مكتبة_نوع_ديفس_حدّث_ريفيسيون_ريسبونس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.UpdateRevisionResponseTypeDef",
    "مكتبة_نوع_ديفس_حدّث_ريفيسيون_ريكويست_نوع_ديف": "mypy_boto3_dataexchange.type_defs.UpdateRevisionRequestTypeDef",
    "مكتبة_نوع_ديفس_حدّث_يفينت_اكتيون_ريسبونس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.UpdateEventActionResponseTypeDef",
    "مكتبة_نوع_ديفس_حدّث_يفينت_اكتيون_ريكويست_نوع_ديف": "mypy_boto3_dataexchange.type_defs.UpdateEventActionRequestTypeDef",
    "مكتبة_نوع_ديفس_داتاباس_LF_تاج_بوليسي_اند_بيرميسيونس_اوتبوت_نوع_ديف": "mypy_boto3_dataexchange.type_defs.DatabaseLFTagPolicyAndPermissionsOutputTypeDef",
    "مكتبة_نوع_ديفس_داتاباس_LF_تاج_بوليسي_اند_بيرميسيونس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.DatabaseLFTagPolicyAndPermissionsTypeDef",
    "مكتبة_نوع_ديفس_داتاباس_LF_تاج_بوليسي_نوع_ديف": "mypy_boto3_dataexchange.type_defs.DatabaseLFTagPolicyTypeDef",
    "مكتبة_نوع_ديفس_ديبريكاتيون_ريكويست_ديتيلس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.DeprecationRequestDetailsTypeDef",
    "مكتبة_نوع_ديفس_ديتيلس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.DetailsTypeDef",
    "مكتبة_نوع_ديفس_ريدشيفت_بيانات_شار_اسيت_ساورك_ينتري_نوع_ديف": "mypy_boto3_dataexchange.type_defs.RedshiftDataShareAssetSourceEntryTypeDef",
    "مكتبة_نوع_ديفس_ريدشيفت_بيانات_شار_اسيت_نوع_ديف": "mypy_boto3_dataexchange.type_defs.RedshiftDataShareAssetTypeDef",
    "مكتبة_نوع_ديفس_ريدشيفت_بيانات_شار_ديتيلس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.RedshiftDataShareDetailsTypeDef",
    "مكتبة_نوع_ديفس_ريسبونس_ديتيلس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.ResponseDetailsTypeDef",
    "مكتبة_نوع_ديفس_ريسبونس_ميتاداتا_نوع_ديف": "mypy_boto3_dataexchange.type_defs.ResponseMetadataTypeDef",
    "مكتبة_نوع_ديفس_ريسيفيد_بيانات_جرانت_سوماريس_ينتري_نوع_ديف": "mypy_boto3_dataexchange.type_defs.ReceivedDataGrantSummariesEntryTypeDef",
    "مكتبة_نوع_ديفس_ريفوك_ريفيسيون_ريسبونس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.RevokeRevisionResponseTypeDef",
    "مكتبة_نوع_ديفس_ريفوك_ريفيسيون_ريكويست_نوع_ديف": "mypy_boto3_dataexchange.type_defs.RevokeRevisionRequestTypeDef",
    "مكتبة_نوع_ديفس_ريفيسيون_بوبليشيد_نوع_ديف": "mypy_boto3_dataexchange.type_defs.RevisionPublishedTypeDef",
    "مكتبة_نوع_ديفس_ريفيسيون_ديستيناتيون_ينتري_نوع_ديف": "mypy_boto3_dataexchange.type_defs.RevisionDestinationEntryTypeDef",
    "مكتبة_نوع_ديفس_ريفيسيون_ينتري_نوع_ديف": "mypy_boto3_dataexchange.type_defs.RevisionEntryTypeDef",
    "مكتبة_نوع_ديفس_ريكويست_ديتيلس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.RequestDetailsTypeDef",
    "مكتبة_نوع_ديفس_ستشيما_تشانج_ديتيلس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.SchemaChangeDetailsTypeDef",
    "مكتبة_نوع_ديفس_ستشيما_تشانج_ريكويست_ديتيلس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.SchemaChangeRequestDetailsTypeDef",
    "مكتبة_نوع_ديفس_سكوب_ديتيلس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.ScopeDetailsTypeDef",
    "مكتبة_نوع_ديفس_سيند_ابي_اسيت_ريسبونس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.SendApiAssetResponseTypeDef",
    "مكتبة_نوع_ديفس_سيند_ابي_اسيت_ريكويست_نوع_ديف": "mypy_boto3_dataexchange.type_defs.SendApiAssetRequestTypeDef",
    "مكتبة_نوع_ديفس_سيند_بيانات_ضبط_نوتيفيكاتيون_ريكويست_نوع_ديف": "mypy_boto3_dataexchange.type_defs.SendDataSetNotificationRequestTypeDef",
    "مكتبة_نوع_ديفس_قائمة_بيانات_جرانتس_ريسبونس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.ListDataGrantsResponseTypeDef",
    "مكتبة_نوع_ديفس_قائمة_بيانات_جرانتس_ريكويست_باجينات_نوع_ديف": "mypy_boto3_dataexchange.type_defs.ListDataGrantsRequestPaginateTypeDef",
    "مكتبة_نوع_ديفس_قائمة_بيانات_جرانتس_ريكويست_نوع_ديف": "mypy_boto3_dataexchange.type_defs.ListDataGrantsRequestTypeDef",
    "مكتبة_نوع_ديفس_قائمة_بيانات_سيتس_ريسبونس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.ListDataSetsResponseTypeDef",
    "مكتبة_نوع_ديفس_قائمة_بيانات_سيتس_ريكويست_باجينات_نوع_ديف": "mypy_boto3_dataexchange.type_defs.ListDataSetsRequestPaginateTypeDef",
    "مكتبة_نوع_ديفس_قائمة_بيانات_سيتس_ريكويست_نوع_ديف": "mypy_boto3_dataexchange.type_defs.ListDataSetsRequestTypeDef",
    "مكتبة_نوع_ديفس_قائمة_بيانات_ضبط_ريفيسيونس_ريسبونس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.ListDataSetRevisionsResponseTypeDef",
    "مكتبة_نوع_ديفس_قائمة_بيانات_ضبط_ريفيسيونس_ريكويست_باجينات_نوع_ديف": "mypy_boto3_dataexchange.type_defs.ListDataSetRevisionsRequestPaginateTypeDef",
    "مكتبة_نوع_ديفس_قائمة_بيانات_ضبط_ريفيسيونس_ريكويست_نوع_ديف": "mypy_boto3_dataexchange.type_defs.ListDataSetRevisionsRequestTypeDef",
    "مكتبة_نوع_ديفس_قائمة_تاجس_فور_ريساورك_ريسبونس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.ListTagsForResourceResponseTypeDef",
    "مكتبة_نوع_ديفس_قائمة_تاجس_فور_ريساورك_ريكويست_نوع_ديف": "mypy_boto3_dataexchange.type_defs.ListTagsForResourceRequestTypeDef",
    "مكتبة_نوع_ديفس_قائمة_جوبس_ريسبونس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.ListJobsResponseTypeDef",
    "مكتبة_نوع_ديفس_قائمة_جوبس_ريكويست_باجينات_نوع_ديف": "mypy_boto3_dataexchange.type_defs.ListJobsRequestPaginateTypeDef",
    "مكتبة_نوع_ديفس_قائمة_جوبس_ريكويست_نوع_ديف": "mypy_boto3_dataexchange.type_defs.ListJobsRequestTypeDef",
    "مكتبة_نوع_ديفس_قائمة_ريسيفيد_بيانات_جرانتس_ريسبونس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.ListReceivedDataGrantsResponseTypeDef",
    "مكتبة_نوع_ديفس_قائمة_ريسيفيد_بيانات_جرانتس_ريكويست_باجينات_نوع_ديف": "mypy_boto3_dataexchange.type_defs.ListReceivedDataGrantsRequestPaginateTypeDef",
    "مكتبة_نوع_ديفس_قائمة_ريسيفيد_بيانات_جرانتس_ريكويست_نوع_ديف": "mypy_boto3_dataexchange.type_defs.ListReceivedDataGrantsRequestTypeDef",
    "مكتبة_نوع_ديفس_قائمة_ريفيسيون_اسيتس_ريسبونس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.ListRevisionAssetsResponseTypeDef",
    "مكتبة_نوع_ديفس_قائمة_ريفيسيون_اسيتس_ريكويست_باجينات_نوع_ديف": "mypy_boto3_dataexchange.type_defs.ListRevisionAssetsRequestPaginateTypeDef",
    "مكتبة_نوع_ديفس_قائمة_ريفيسيون_اسيتس_ريكويست_نوع_ديف": "mypy_boto3_dataexchange.type_defs.ListRevisionAssetsRequestTypeDef",
    "مكتبة_نوع_ديفس_قائمة_يفينت_اكتيونس_ريسبونس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.ListEventActionsResponseTypeDef",
    "مكتبة_نوع_ديفس_قائمة_يفينت_اكتيونس_ريكويست_باجينات_نوع_ديف": "mypy_boto3_dataexchange.type_defs.ListEventActionsRequestPaginateTypeDef",
    "مكتبة_نوع_ديفس_قائمة_يفينت_اكتيونس_ريكويست_نوع_ديف": "mypy_boto3_dataexchange.type_defs.ListEventActionsRequestTypeDef",
    "مكتبة_نوع_ديفس_كانسيل_جوب_ريكويست_نوع_ديف": "mypy_boto3_dataexchange.type_defs.CancelJobRequestTypeDef",
    "مكتبة_نوع_ديفس_كمس_مفتاح_إلى_جرانت_نوع_ديف": "mypy_boto3_dataexchange.type_defs.KmsKeyToGrantTypeDef",
    "مكتبة_نوع_ديفس_لاك_فورماتيون_بيانات_بيرميسيون_اسيت_نوع_ديف": "mypy_boto3_dataexchange.type_defs.LakeFormationDataPermissionAssetTypeDef",
    "مكتبة_نوع_ديفس_لاك_فورماتيون_بيانات_بيرميسيون_ديتيلس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.LakeFormationDataPermissionDetailsTypeDef",
    "مكتبة_نوع_ديفس_لاك_فورماتيون_تاج_بوليسي_ديتيلس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.LakeFormationTagPolicyDetailsTypeDef",
    "مكتبة_نوع_ديفس_نوتيفيكاتيون_ديتيلس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.NotificationDetailsTypeDef",
    "مكتبة_نوع_ديفس_وريجين_ديتيلس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.OriginDetailsTypeDef",
    "مكتبة_نوع_ديفس_ونتاج_ريساورك_ريكويست_نوع_ديف": "mypy_boto3_dataexchange.type_defs.UntagResourceRequestTypeDef",
    "مكتبة_نوع_ديفس_يفينت_اكتيون_ينتري_نوع_ديف": "mypy_boto3_dataexchange.type_defs.EventActionEntryTypeDef",
    "مكتبة_نوع_ديفس_يفينت_نوع_ديف": "mypy_boto3_dataexchange.type_defs.EventTypeDef",
    "مكتبة_نوع_ديفس_يكسبورت_اسيت_إلى_سيجنيد_ورل_ريسبونس_ديتيلس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.ExportAssetToSignedUrlResponseDetailsTypeDef",
    "مكتبة_نوع_ديفس_يكسبورت_اسيت_إلى_سيجنيد_ورل_ريكويست_ديتيلس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.ExportAssetToSignedUrlRequestDetailsTypeDef",
    "مكتبة_نوع_ديفس_يكسبورت_اسيتس_إلى_S_3_ريسبونس_ديتيلس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.ExportAssetsToS3ResponseDetailsTypeDef",
    "مكتبة_نوع_ديفس_يكسبورت_اسيتس_إلى_S_3_ريكويست_ديتيلس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.ExportAssetsToS3RequestDetailsTypeDef",
    "مكتبة_نوع_ديفس_يكسبورت_ريفيسيونس_إلى_S_3_ريسبونس_ديتيلس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.ExportRevisionsToS3ResponseDetailsTypeDef",
    "مكتبة_نوع_ديفس_يكسبورت_ريفيسيونس_إلى_S_3_ريكويست_ديتيلس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.ExportRevisionsToS3RequestDetailsTypeDef",
    "مكتبة_نوع_ديفس_يكسبورت_سيرفير_سيد_ينكريبتيون_نوع_ديف": "mypy_boto3_dataexchange.type_defs.ExportServerSideEncryptionTypeDef",
    "مكتبة_نوع_ديفس_يمبتي_ريسبونس_ميتاداتا_نوع_ديف": "mypy_boto3_dataexchange.type_defs.EmptyResponseMetadataTypeDef",
    "مكتبة_نوع_ديفس_يمبورت_اسيت_فروم_ابي_جاتيوي_ابي_ريسبونس_ديتيلس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.ImportAssetFromApiGatewayApiResponseDetailsTypeDef",
    "مكتبة_نوع_ديفس_يمبورت_اسيت_فروم_ابي_جاتيوي_ابي_ريكويست_ديتيلس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.ImportAssetFromApiGatewayApiRequestDetailsTypeDef",
    "مكتبة_نوع_ديفس_يمبورت_اسيت_فروم_سيجنيد_ورل_جوب_خطأ_ديتيلس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.ImportAssetFromSignedUrlJobErrorDetailsTypeDef",
    "مكتبة_نوع_ديفس_يمبورت_اسيت_فروم_سيجنيد_ورل_ريسبونس_ديتيلس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.ImportAssetFromSignedUrlResponseDetailsTypeDef",
    "مكتبة_نوع_ديفس_يمبورت_اسيت_فروم_سيجنيد_ورل_ريكويست_ديتيلس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.ImportAssetFromSignedUrlRequestDetailsTypeDef",
    "مكتبة_نوع_ديفس_يمبورت_اسيتس_فروم_S_3_ريسبونس_ديتيلس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.ImportAssetsFromS3ResponseDetailsTypeDef",
    "مكتبة_نوع_ديفس_يمبورت_اسيتس_فروم_S_3_ريكويست_ديتيلس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.ImportAssetsFromS3RequestDetailsTypeDef",
    "مكتبة_نوع_ديفس_يمبورت_اسيتس_فروم_ريدشيفت_بيانات_شاريس_ريسبونس_ديتيلس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.ImportAssetsFromRedshiftDataSharesResponseDetailsTypeDef",
    "مكتبة_نوع_ديفس_يمبورت_اسيتس_فروم_ريدشيفت_بيانات_شاريس_ريكويست_ديتيلس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.ImportAssetsFromRedshiftDataSharesRequestDetailsTypeDef",
    "مكتبة_نوع_ديفس_يمبورت_اسيتس_فروم_لاك_فورماتيون_تاج_بوليسي_ريسبونس_ديتيلس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.ImportAssetsFromLakeFormationTagPolicyResponseDetailsTypeDef",
    "مكتبة_نوع_ديفس_يمبورت_اسيتس_فروم_لاك_فورماتيون_تاج_بوليسي_ريكويست_ديتيلس_نوع_ديف": "mypy_boto3_dataexchange.type_defs.ImportAssetsFromLakeFormationTagPolicyRequestDetailsTypeDef",
}

MYPY_BOTO3_DATAEXCHANGE_CONSTS = {
    "مكتبة_باجيناتور_TYPE_تشيكينج": "mypy_boto3_dataexchange.paginator.TYPE_CHECKING",
}

IMPORT_MODULES = ['mypy_boto3_dataexchange', 'mypy_boto3_dataexchange.client', 'mypy_boto3_dataexchange.paginator', 'mypy_boto3_dataexchange.type_defs']
IMPORT_CHECK = r"(?<![\w.])(?:mypy_boto3_dataexchange)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MYPY_BOTO3_DATAEXCHANGE_HELP = [
    "# mypy_boto3_dataexchange - مكتبة mypy_boto3_dataexchange للغة APL",
]

_MYPY_BOTO3_DATAEXCHANGE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mypy_boto3_dataexchange_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MYPY_BOTO3_DATAEXCHANGE_CONSTS:
        return MYPY_BOTO3_DATAEXCHANGE_CONSTS[word]
    if word in MYPY_BOTO3_DATAEXCHANGE_FUNCS:
        return MYPY_BOTO3_DATAEXCHANGE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MYPY_BOTO3_DATAEXCHANGE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MYPY_BOTO3_DATAEXCHANGE_TOKEN.sub(_mypy_boto3_dataexchange_replace, text)
