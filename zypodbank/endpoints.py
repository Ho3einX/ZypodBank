from __future__ import annotations
from typing import Any, Optional

class _Namespace:
    __slots__ = ('_c',)

    def __init__(self, client):
        self._c = client

class _AIChat(_Namespace):

    async def get_conversation_history(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/AIChat/GetConversationHistory', json=json, params=params, encrypt=encrypt, **kw)

    async def like_message(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/AIChat/LikeMessage', json=json, params=params, encrypt=encrypt, **kw)

    async def send_message(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/AIChat/SendMessage', json=json, params=params, encrypt=encrypt, **kw)

class _Account(_Namespace):

    async def check_authorization_level(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/Account/CheckAuthorizationLevel', json=json, params=params, encrypt=encrypt, **kw)

    async def check_user_authorization(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/Account/CheckUserAuthorization', json=json, params=params, encrypt=encrypt, **kw)

    async def get_inquiry_status(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/Account/GetInquiryStatus', json=json, params=params, encrypt=encrypt, **kw)

    async def get_my_profile(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/Account/GetMyProfile', json=json, params=params, encrypt=encrypt, **kw)

    async def get_sayyah_status(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/Account/GetSayyahStatus', json=json, params=params, encrypt=encrypt, **kw)

    async def matching_mobile_number_with_national_code(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/Account/MatchingMobileNumberWithNationalCode', json=json, params=params, encrypt=encrypt, **kw)

    async def authenticate_through_sso(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Account/AuthenticateThroughSso', json=json, params=params, encrypt=encrypt, **kw)

    async def auto_login_service(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Account/AutoLoginService', json=json, params=params, encrypt=encrypt, **kw)

    async def create_parent_deposit_account(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Account/CreateParentDepositAccount', json=json, params=params, encrypt=encrypt, **kw)

    async def parent_sayyah_resend_otp(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Account/ParentSayyahResendOtp', json=json, params=params, encrypt=encrypt, **kw)

    async def parent_sayyah_verify_otp(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Account/ParentSayyahVerifyOtp', json=json, params=params, encrypt=encrypt, **kw)

    async def refresh_token(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Account/RefreshToken', json=json, params=params, encrypt=encrypt, **kw)

    async def request_otp(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Account/RequestOtp', json=json, params=params, encrypt=encrypt, **kw)

    async def revoke_token(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Account/RevokeToken', json=json, params=params, encrypt=encrypt, **kw)

    async def update_my_profile(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Account/UpdateMyProfile', json=json, params=params, encrypt=encrypt, **kw)

    async def update_my_profile_image(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Account/UpdateMyProfileImage', json=json, params=params, encrypt=encrypt, **kw)

    async def verify_by_video(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Account/VerifyByVideo', json=json, params=params, encrypt=encrypt, **kw)

    async def verify_otp(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Account/VerifyOtp', json=json, params=params, encrypt=encrypt, **kw)

    async def zybank_child_login(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Account/ZybankChildLogin', json=json, params=params, encrypt=encrypt, **kw)

    async def zybank_request_otp(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Account/ZybankRequestOtp', json=json, params=params, encrypt=encrypt, **kw)

    async def zybank_verify_otp(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Account/ZybankVerifyOtp', json=json, params=params, encrypt=encrypt, **kw)

class _AutomatedActionSettings(_Namespace):

    async def get_automated_actions_deposits_for_destination(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/AutomatedActionSettings/GetAutomatedActionsDepositsForDestination', json=json, params=params, encrypt=encrypt, **kw)

    async def get_automated_actions_for_destination(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/AutomatedActionSettings/GetAutomatedActionsForDestination', json=json, params=params, encrypt=encrypt, **kw)

    async def create(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/AutomatedActionSettings/Create', json=json, params=params, encrypt=encrypt, **kw)

    async def deactive(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/AutomatedActionSettings/Deactive', json=json, params=params, encrypt=encrypt, **kw)

class _BaseInfo(_Namespace):

    async def application_introducing(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/BaseInfo/ApplicationIntroducing', json=json, params=params, encrypt=encrypt, **kw)

    async def get_accessory_info(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/BaseInfo/GetAccessoryInfo', json=json, params=params, encrypt=encrypt, **kw)

    async def get_adulthood_guide(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/BaseInfo/GetAdulthoodGuide', json=json, params=params, encrypt=encrypt, **kw)

    async def get_all_campaign(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/BaseInfo/GetAllCampaign', json=json, params=params, encrypt=encrypt, **kw)

    async def get_application_features_info(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/BaseInfo/GetApplicationFeaturesInfo', json=json, params=params, encrypt=encrypt, **kw)

    async def get_application_info(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/BaseInfo/GetApplicationInfo', json=json, params=params, encrypt=encrypt, **kw)

    async def get_banner(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/BaseInfo/GetBanner', json=json, params=params, encrypt=encrypt, **kw)

    async def get_card_type_guide(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/BaseInfo/GetCardTypeGuide', json=json, params=params, encrypt=encrypt, **kw)

    async def get_faq(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/BaseInfo/GetFaq', json=json, params=params, encrypt=encrypt, **kw)

    async def get_faq_by_taxonomy(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/BaseInfo/GetFaqByTaxonomy', json=json, params=params, encrypt=encrypt, **kw)

    async def get_faq_category(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/BaseInfo/GetFaqCategory', json=json, params=params, encrypt=encrypt, **kw)

    async def get_faq_taxonomy(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/BaseInfo/GetFaqTaxonomy', json=json, params=params, encrypt=encrypt, **kw)

    async def get_faq_taxonomy_by_category(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/BaseInfo/GetFaqTaxonomyByCategory', json=json, params=params, encrypt=encrypt, **kw)

    async def get_guide_info(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/BaseInfo/GetGuideInfo', json=json, params=params, encrypt=encrypt, **kw)

    async def get_health_services(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/BaseInfo/GetHealthServices', json=json, params=params, encrypt=encrypt, **kw)

    async def get_investment_guide(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/BaseInfo/GetInvestmentGuide', json=json, params=params, encrypt=encrypt, **kw)

    async def get_piggy_guide(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/BaseInfo/GetPiggyGuide', json=json, params=params, encrypt=encrypt, **kw)

    async def get_rules(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/BaseInfo/GetRules', json=json, params=params, encrypt=encrypt, **kw)

    async def bookmark_cms_content(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/BaseInfo/BookmarkCmsContent', json=json, params=params, encrypt=encrypt, **kw)

    async def get_accessory_info_2(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/BaseInfo/GetAccessoryInfo', json=json, params=params, encrypt=encrypt, **kw)

    async def like_cms_content(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/BaseInfo/LikeCmsContent', json=json, params=params, encrypt=encrypt, **kw)

    async def rate_cms_content(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/BaseInfo/RateCmsContent', json=json, params=params, encrypt=encrypt, **kw)

class _Card(_Namespace):

    async def get_all_child_cards(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/Card/GetAllChildCards', json=json, params=params, encrypt=encrypt, **kw)

    async def get_allowed_group_card(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/Card/GetAllowedGroupCard', json=json, params=params, encrypt=encrypt, **kw)

    async def get_base_card_info(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/Card/GetBaseCardInfo', json=json, params=params, encrypt=encrypt, **kw)

    async def get_card_design(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/Card/GetCardDesign', json=json, params=params, encrypt=encrypt, **kw)

    async def get_card_issuance_eligibility(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/Card/GetCardIssuanceEligibility', json=json, params=params, encrypt=encrypt, **kw)

    async def get_eligible_card_type(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/Card/GetEligibleCardType', json=json, params=params, encrypt=encrypt, **kw)

    async def get_user_card_request_info(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/Card/GetUserCardRequestInfo', json=json, params=params, encrypt=encrypt, **kw)

    async def add_user_card_request_info(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Card/AddUserCardRequestInfo', json=json, params=params, encrypt=encrypt, **kw)

    async def change_card_pin(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Card/ChangeCardPin', json=json, params=params, encrypt=encrypt, **kw)

    async def change_card_pin_by_user(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Card/ChangeCardPinByUser', json=json, params=params, encrypt=encrypt, **kw)

    async def disable_card(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Card/DisableCard', json=json, params=params, encrypt=encrypt, **kw)

    async def generate_encrypted_accessory_redirect_url(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Card/GenerateEncryptedAccessoryRedirectUrl', json=json, params=params, encrypt=encrypt, **kw)

    async def issue_child_card(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Card/IssueChildCard', json=json, params=params, encrypt=encrypt, **kw)

    async def issue_logical_and_physical_card(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Card/IssueLogicalAndPhysicalCard', json=json, params=params, encrypt=encrypt, **kw)

    async def issue_logical_and_physical_replica_card(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Card/IssueLogicalAndPhysicalReplicaCard', json=json, params=params, encrypt=encrypt, **kw)

    async def issue_physical_card(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Card/IssuePhysicalCard', json=json, params=params, encrypt=encrypt, **kw)

    async def request_activation(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Card/RequestActivation', json=json, params=params, encrypt=encrypt, **kw)

    async def verify_activation(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Card/VerifyActivation', json=json, params=params, encrypt=encrypt, **kw)

class _Chat(_Namespace):

    async def update_thread(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/Chat/UpdateThread', json=json, params=params, encrypt=encrypt, **kw)

    async def create_thread(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Chat/CreateThread', json=json, params=params, encrypt=encrypt, **kw)

    async def update_thread_title(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Chat/UpdateThreadTitle', json=json, params=params, encrypt=encrypt, **kw)

class _ChatSurvey(_Namespace):

    async def get_chat_survey(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/ChatSurvey/GetChatSurvey', json=json, params=params, encrypt=encrypt, **kw)

    async def add_rate(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/ChatSurvey/AddRate', json=json, params=params, encrypt=encrypt, **kw)

class _Delivery(_Namespace):

    async def get_address_by_postal_code(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/Delivery/GetAddressByPostalCode', json=json, params=params, encrypt=encrypt, **kw)

    async def get_card_order(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/Delivery/GetCardOrder', json=json, params=params, encrypt=encrypt, **kw)

    async def change_order_delivery_status(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Delivery/ChangeOrderDeliveryStatus', json=json, params=params, encrypt=encrypt, **kw)

    async def create_new_order_for_returned_order(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Delivery/CreateNewOrderForReturnedOrder', json=json, params=params, encrypt=encrypt, **kw)

    async def generate_encrypted_accessory_tracking_redirect_url(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Delivery/GenerateEncryptedAccessoryTrackingRedirectUrl', json=json, params=params, encrypt=encrypt, **kw)

class _Family(_Namespace):

    async def get_child_inquiries(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/Family/GetChildInquiries', json=json, params=params, encrypt=encrypt, **kw)

    async def get_child_profile_data(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/Family/GetChildProfileData', json=json, params=params, encrypt=encrypt, **kw)

    async def get_child_sayyah(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/Family/GetChildSayyah', json=json, params=params, encrypt=encrypt, **kw)

    async def get_my_family_relations(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/Family/GetMyFamilyRelations', json=json, params=params, encrypt=encrypt, **kw)

    async def add_spouse(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Family/AddSpouse', json=json, params=params, encrypt=encrypt, **kw)

    async def authorize_child(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Family/AuthorizeChild', json=json, params=params, encrypt=encrypt, **kw)

    async def child_sayyah_resend_otp(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Family/ChildSayyahResendOtp', json=json, params=params, encrypt=encrypt, **kw)

    async def child_sayyah_verify_otp(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Family/ChildSayyahVerifyOtp', json=json, params=params, encrypt=encrypt, **kw)

    async def create_child(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Family/CreateChild', json=json, params=params, encrypt=encrypt, **kw)

    async def create_child_deposit_account(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Family/CreateChildDepositAccount', json=json, params=params, encrypt=encrypt, **kw)

    async def create_digital_account_for_child(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Family/CreateDigitalAccountForChild', json=json, params=params, encrypt=encrypt, **kw)

    async def deactive_child(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Family/DeactiveChild', json=json, params=params, encrypt=encrypt, **kw)

    async def grant_permission(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Family/GrantPermission', json=json, params=params, encrypt=encrypt, **kw)

    async def prepare_for_child_authorization(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Family/PrepareForChildAuthorization', json=json, params=params, encrypt=encrypt, **kw)

    async def reject_permission(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Family/RejectPermission', json=json, params=params, encrypt=encrypt, **kw)

    async def request_permission(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Family/RequestPermission', json=json, params=params, encrypt=encrypt, **kw)

    async def retry_to_create_digital_account(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Family/RetryToCreateDigitalAccount', json=json, params=params, encrypt=encrypt, **kw)

    async def update_child(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Family/UpdateChild', json=json, params=params, encrypt=encrypt, **kw)

    async def update_profile_image_of_child(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Family/UpdateProfileImageOfChild', json=json, params=params, encrypt=encrypt, **kw)

    async def verify_parent_child_relationships(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Family/VerifyParentChildRelationships', json=json, params=params, encrypt=encrypt, **kw)

class _HealthInsurancePlan(_Namespace):

    async def get_all(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/HealthInsurancePlan/GetAll', json=json, params=params, encrypt=encrypt, **kw)

    async def get_by_id(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/HealthInsurancePlan/GetById', json=json, params=params, encrypt=encrypt, **kw)

    async def get_subscriptions(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/HealthInsurancePlan/GetSubscriptions', json=json, params=params, encrypt=encrypt, **kw)

    async def subscribe(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/HealthInsurancePlan/Subscribe', json=json, params=params, encrypt=encrypt, **kw)

class _Loan(_Namespace):

    async def calculate_installments(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/Loan/CalculateInstallments', json=json, params=params, encrypt=encrypt, **kw)

    async def get_all_my_children_loans(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/Loan/GetAllMyChildrenLoans', json=json, params=params, encrypt=encrypt, **kw)

    async def get_available_loan(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/Loan/GetAvailableLoan', json=json, params=params, encrypt=encrypt, **kw)

    async def get_loan_item_invoice_list(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/Loan/GetLoanItemInvoiceList', json=json, params=params, encrypt=encrypt, **kw)

    async def get_my_children_loan_installments(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/Loan/GetMyChildrenLoanInstallments', json=json, params=params, encrypt=encrypt, **kw)

    async def get_open_subscription_for_my_child(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/Loan/GetOpenSubscriptionForMyChild', json=json, params=params, encrypt=encrypt, **kw)

    async def loan_calculator(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/Loan/LoanCalculator', json=json, params=params, encrypt=encrypt, **kw)

    async def loan_pre_settlement(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Loan/LoanPreSettlement', json=json, params=params, encrypt=encrypt, **kw)

    async def pay_installment(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Loan/PayInstallment', json=json, params=params, encrypt=encrypt, **kw)

class _LoanContract(_Namespace):

    async def get_agreements(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/LoanContract/GetAgreements', json=json, params=params, encrypt=encrypt, **kw)

    async def get_loan_contracts_summary(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/LoanContract/GetLoanContractsSummary', json=json, params=params, encrypt=encrypt, **kw)

    async def get_my_children_loan_contract_subscription(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/LoanContract/GetMyChildrenLoanContractSubscription', json=json, params=params, encrypt=encrypt, **kw)

    async def add_user_to_loan_contract(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/LoanContract/AddUserToLoanContract', json=json, params=params, encrypt=encrypt, **kw)

    async def confirm_agreements(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/LoanContract/ConfirmAgreements', json=json, params=params, encrypt=encrypt, **kw)

    async def remove_user_from_loan_contract(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/LoanContract/RemoveUserFromLoanContract', json=json, params=params, encrypt=encrypt, **kw)

    async def verify_agreements(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/LoanContract/VerifyAgreements', json=json, params=params, encrypt=encrypt, **kw)

class _LoanInquiry(_Namespace):

    async def get_status(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/LoanInquiry/GetStatus', json=json, params=params, encrypt=encrypt, **kw)

    async def inquiry_request(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/LoanInquiry/InquiryRequest', json=json, params=params, encrypt=encrypt, **kw)

class _Locale(_Namespace):

    async def get_cities(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/Locale/GetCities', json=json, params=params, encrypt=encrypt, **kw)

    async def get_states(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/Locale/GetStates', json=json, params=params, encrypt=encrypt, **kw)

class _LongTermDeposit(_Namespace):

    async def get_deposit_transactions(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/LongTermDeposit/GetDepositTransactions', json=json, params=params, encrypt=encrypt, **kw)

    async def create_for_child_from_parent_wallet(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/LongTermDeposit/CreateForChildFromParentWallet', json=json, params=params, encrypt=encrypt, **kw)

    async def transfer_from_deposit_to_child_wallet(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/LongTermDeposit/TransferFromDepositToChildWallet', json=json, params=params, encrypt=encrypt, **kw)

    async def transfer_from_my_wallet_to_deposit(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/LongTermDeposit/TransferFromMyWalletToDeposit', json=json, params=params, encrypt=encrypt, **kw)

class _Lottery(_Namespace):

    async def get_all_lotteries(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/Lottery/GetAllLotteries', json=json, params=params, encrypt=encrypt, **kw)

    async def get_rewards_of_lottery(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/Lottery/GetRewardsOfLottery', json=json, params=params, encrypt=encrypt, **kw)

    async def get_winners(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/Lottery/GetWinners', json=json, params=params, encrypt=encrypt, **kw)

class _Message(_Namespace):

    async def get_user_message(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/Message/GetUserMessage', json=json, params=params, encrypt=encrypt, **kw)

    async def see(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Message/See', json=json, params=params, encrypt=encrypt, **kw)

class _ParentingContent(_Namespace):

    async def can_user_ask_question(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/ParentingContent/CanUserAskQuestion', json=json, params=params, encrypt=encrypt, **kw)

    async def get_age_related_suggested_contents(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/ParentingContent/GetAgeRelatedSuggestedContents', json=json, params=params, encrypt=encrypt, **kw)

    async def get_all_questions_list(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/ParentingContent/GetAllQuestionsList', json=json, params=params, encrypt=encrypt, **kw)

    async def get_all_story_list(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/ParentingContent/GetAllStoryList', json=json, params=params, encrypt=encrypt, **kw)

    async def get_my_bookmarked_questions(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/ParentingContent/GetMyBookmarkedQuestions', json=json, params=params, encrypt=encrypt, **kw)

    async def get_my_bookmarked_suggested_contents(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/ParentingContent/GetMyBookmarkedSuggestedContents', json=json, params=params, encrypt=encrypt, **kw)

    async def get_my_questions_list(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/ParentingContent/GetMyQuestionsList', json=json, params=params, encrypt=encrypt, **kw)

    async def get_parenting_categories(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/ParentingContent/GetParentingCategories', json=json, params=params, encrypt=encrypt, **kw)

    async def get_question_by_id(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/ParentingContent/GetQuestionById', json=json, params=params, encrypt=encrypt, **kw)

    async def get_question_promotion_models(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/ParentingContent/GetQuestionPromotionModels', json=json, params=params, encrypt=encrypt, **kw)

    async def get_story_by_id(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/ParentingContent/GetStoryById', json=json, params=params, encrypt=encrypt, **kw)

    async def get_suggested_content_by_id(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/ParentingContent/GetSuggestedContentById', json=json, params=params, encrypt=encrypt, **kw)

    async def get_suggested_contents(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/ParentingContent/GetSuggestedContents', json=json, params=params, encrypt=encrypt, **kw)

    async def ask_question(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/ParentingContent/AskQuestion', json=json, params=params, encrypt=encrypt, **kw)

class _Piggy(_Namespace):

    async def get_account_bill(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/Piggy/GetAccountBill', json=json, params=params, encrypt=encrypt, **kw)

    async def get_child_piggy(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/Piggy/GetChildPiggy', json=json, params=params, encrypt=encrypt, **kw)

    async def get_credit(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/Piggy/GetCredit', json=json, params=params, encrypt=encrypt, **kw)

    async def get_icons(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/Piggy/GetIcons', json=json, params=params, encrypt=encrypt, **kw)

    async def get_lottery_piggy_score(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/Piggy/GetLotteryPiggyScore', json=json, params=params, encrypt=encrypt, **kw)

    async def get_my_children_piggies(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/Piggy/GetMyChildrenPiggies', json=json, params=params, encrypt=encrypt, **kw)

    async def get_piggy_by_id(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/Piggy/GetPiggyById', json=json, params=params, encrypt=encrypt, **kw)

    async def break_(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Piggy/Break', json=json, params=params, encrypt=encrypt, **kw)

    async def create_child_piggy(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Piggy/CreateChildPiggy', json=json, params=params, encrypt=encrypt, **kw)

    async def create_lottery_piggy_for_child(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Piggy/CreateLotteryPiggyForChild', json=json, params=params, encrypt=encrypt, **kw)

    async def deposit(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Piggy/Deposit', json=json, params=params, encrypt=encrypt, **kw)

    async def update(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Piggy/Update', json=json, params=params, encrypt=encrypt, **kw)

    async def verify_deposit(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Piggy/VerifyDeposit', json=json, params=params, encrypt=encrypt, **kw)

class _Referrer(_Namespace):

    async def get_my_referrers(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/Referrer/GetMyReferrers', json=json, params=params, encrypt=encrypt, **kw)

    async def get_referrer_of_user(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/Referrer/GetReferrerOfUser', json=json, params=params, encrypt=encrypt, **kw)

    async def get_referrer_reward_info_of_user(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/Referrer/GetReferrerRewardInfoOfUser', json=json, params=params, encrypt=encrypt, **kw)

    async def get_referrer_steps_info(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/Referrer/GetReferrerStepsInfo', json=json, params=params, encrypt=encrypt, **kw)

    async def add_referrer(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Referrer/AddReferrer', json=json, params=params, encrypt=encrypt, **kw)

    async def create_with_user_token(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Referrer/CreateWithUserToken', json=json, params=params, encrypt=encrypt, **kw)

    async def register_gift_code(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Referrer/RegisterGiftCode', json=json, params=params, encrypt=encrypt, **kw)

class _ShopCenter(_Namespace):

    async def get_branch_by_id(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/ShopCenter/GetBranchById', json=json, params=params, encrypt=encrypt, **kw)

    async def get_branches(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/ShopCenter/GetBranches', json=json, params=params, encrypt=encrypt, **kw)

    async def get_preregister_one_click_product(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/ShopCenter/GetPreregisterOneClickProduct', json=json, params=params, encrypt=encrypt, **kw)

    async def get_product_to_sell(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/ShopCenter/GetProductToSell', json=json, params=params, encrypt=encrypt, **kw)

    async def buy_one_click_product(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/ShopCenter/BuyOneClickProduct', json=json, params=params, encrypt=encrypt, **kw)

    async def cancel_preregister_one_click_product(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/ShopCenter/CancelPreregisterOneClickProduct', json=json, params=params, encrypt=encrypt, **kw)

    async def preregister_one_click_product(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/ShopCenter/PreregisterOneClickProduct', json=json, params=params, encrypt=encrypt, **kw)

    async def verify_block_credit_for_one_click(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/ShopCenter/VerifyBlockCreditForOneClick', json=json, params=params, encrypt=encrypt, **kw)

class _Social(_Namespace):

    async def get_received_relation_requests(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/Social/GetReceivedRelationRequests', json=json, params=params, encrypt=encrypt, **kw)

    async def accept(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Social/Accept', json=json, params=params, encrypt=encrypt, **kw)

class _System(_Namespace):

    async def is_services_faulty(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/System/IsServicesFaulty', json=json, params=params, encrypt=encrypt, **kw)

class _UserAddress(_Namespace):

    async def check_residence(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/UserAddress/CheckResidence', json=json, params=params, encrypt=encrypt, **kw)

    async def get_address(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/UserAddress/GetAddress', json=json, params=params, encrypt=encrypt, **kw)

    async def create_address(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/UserAddress/CreateAddress', json=json, params=params, encrypt=encrypt, **kw)

    async def delete_address(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/UserAddress/DeleteAddress', json=json, params=params, encrypt=encrypt, **kw)

    async def update_address(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/UserAddress/UpdateAddress', json=json, params=params, encrypt=encrypt, **kw)

class _Wallet(_Namespace):

    async def get_child_wallet_account_bill(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/Wallet/GetChildWalletAccountBill', json=json, params=params, encrypt=encrypt, **kw)

    async def get_child_wallet_credit(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/Wallet/GetChildWalletCredit', json=json, params=params, encrypt=encrypt, **kw)

    async def get_child_wallet_credit_aggregator(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/Wallet/GetChildWalletCreditAggregator', json=json, params=params, encrypt=encrypt, **kw)

    async def get_family_wallet_account_bill(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/Wallet/GetFamilyWalletAccountBill', json=json, params=params, encrypt=encrypt, **kw)

    async def get_my_wallet_account_bill(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/Wallet/GetMyWalletAccountBill', json=json, params=params, encrypt=encrypt, **kw)

    async def get_my_wallet_credit(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('GET', '/api/Wallet/GetMyWalletCredit', json=json, params=params, encrypt=encrypt, **kw)

    async def confirm_permission(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Wallet/ConfirmPermission', json=json, params=params, encrypt=encrypt, **kw)

    async def deposit(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Wallet/Deposit', json=json, params=params, encrypt=encrypt, **kw)

    async def grant_my_child_permission(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Wallet/GrantMyChildPermission', json=json, params=params, encrypt=encrypt, **kw)

    async def is_exist_permission(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Wallet/IsExistPermission', json=json, params=params, encrypt=encrypt, **kw)

    async def request_permission(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Wallet/RequestPermission', json=json, params=params, encrypt=encrypt, **kw)

    async def transfer_all_credit_to_parent_from_child_wallet(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Wallet/TransferAllCreditToParentFromChildWallet', json=json, params=params, encrypt=encrypt, **kw)

    async def transfer_to_parent_from_child_wallet(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Wallet/TransferToParentFromChildWallet', json=json, params=params, encrypt=encrypt, **kw)

    async def transfer_to_relation(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Wallet/TransferToRelation', json=json, params=params, encrypt=encrypt, **kw)

    async def verify_transfer_to_relation(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Wallet/VerifyTransferToRelation', json=json, params=params, encrypt=encrypt, **kw)

class _Attachment(_Namespace):

    async def prepare_for_authorization(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Attachment/PrepareForAuthorization', json=json, params=params, encrypt=encrypt, **kw)

class _ClientMessage(_Namespace):

    async def create(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/ClientMessage/Create', json=json, params=params, encrypt=encrypt, **kw)

class _Device(_Namespace):

    async def foreign_service_auto_login(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Device/ForeignServiceAutoLogin', json=json, params=params, encrypt=encrypt, **kw)

    async def handshake(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Device/Handshake', json=json, params=params, encrypt=encrypt, **kw)

    async def register(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Device/Register', json=json, params=params, encrypt=encrypt, **kw)

    async def zybank_handshake(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Device/ZybankHandshake', json=json, params=params, encrypt=encrypt, **kw)

class _Encryption(_Namespace):

    async def encrypt(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/Encryption/Encrypt', json=json, params=params, encrypt=encrypt, **kw)

class _VideoBanking(_Namespace):

    async def get_video_banking_link(self, *, json: Optional[Any]=None, params: Optional[dict]=None, encrypt: bool=False, **kw) -> Any:
        return await self._c._request('POST', '/api/VideoBanking/GetVideoBankingLink', json=json, params=params, encrypt=encrypt, **kw)
NAMESPACES = {'a_i_chat': _AIChat, 'account': _Account, 'automated_action_settings': _AutomatedActionSettings, 'base_info': _BaseInfo, 'card': _Card, 'chat': _Chat, 'chat_survey': _ChatSurvey, 'delivery': _Delivery, 'family': _Family, 'health_insurance_plan': _HealthInsurancePlan, 'loan': _Loan, 'loan_contract': _LoanContract, 'loan_inquiry': _LoanInquiry, 'locale': _Locale, 'long_term_deposit': _LongTermDeposit, 'lottery': _Lottery, 'message': _Message, 'parenting_content': _ParentingContent, 'piggy': _Piggy, 'referrer': _Referrer, 'shop_center': _ShopCenter, 'social': _Social, 'system': _System, 'user_address': _UserAddress, 'wallet': _Wallet, 'attachment': _Attachment, 'client_message': _ClientMessage, 'device': _Device, 'encryption': _Encryption, 'video_banking': _VideoBanking}
