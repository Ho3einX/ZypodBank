# فهرست کامل اندپوینت‌ها

در مجموع **204 اندپوینت** در **30 کنترلر**. هر کنترلر از طریق `client.<namespace>` در دسترس است.


## AIChat  — `client.a_i_chat`  (3)

| متد | تابع پایتون | مسیر |
|---|---|---|
| `GET` | `a_i_chat.get_conversation_history()` | `/api/AIChat/GetConversationHistory` |
| `POST` | `a_i_chat.like_message()` | `/api/AIChat/LikeMessage` |
| `POST` | `a_i_chat.send_message()` | `/api/AIChat/SendMessage` |

## Account  — `client.account`  (21)

| متد | تابع پایتون | مسیر |
|---|---|---|
| `GET` | `account.check_authorization_level()` | `/api/Account/CheckAuthorizationLevel` |
| `GET` | `account.check_user_authorization()` | `/api/Account/CheckUserAuthorization` |
| `GET` | `account.get_inquiry_status()` | `/api/Account/GetInquiryStatus` |
| `GET` | `account.get_my_profile()` | `/api/Account/GetMyProfile` |
| `GET` | `account.get_sayyah_status()` | `/api/Account/GetSayyahStatus` |
| `GET` | `account.matching_mobile_number_with_national_code()` | `/api/Account/MatchingMobileNumberWithNationalCode` |
| `POST` | `account.authenticate_through_sso()` | `/api/Account/AuthenticateThroughSso` |
| `POST` | `account.auto_login_service()` | `/api/Account/AutoLoginService` |
| `POST` | `account.create_parent_deposit_account()` | `/api/Account/CreateParentDepositAccount` |
| `POST` | `account.parent_sayyah_resend_otp()` | `/api/Account/ParentSayyahResendOtp` |
| `POST` | `account.parent_sayyah_verify_otp()` | `/api/Account/ParentSayyahVerifyOtp` |
| `POST` | `account.refresh_token()` | `/api/Account/RefreshToken` |
| `POST` | `account.request_otp()` | `/api/Account/RequestOtp` |
| `POST` | `account.revoke_token()` | `/api/Account/RevokeToken` |
| `POST` | `account.update_my_profile()` | `/api/Account/UpdateMyProfile` |
| `POST` | `account.update_my_profile_image()` | `/api/Account/UpdateMyProfileImage` |
| `POST` | `account.verify_by_video()` | `/api/Account/VerifyByVideo` |
| `POST` | `account.verify_otp()` | `/api/Account/VerifyOtp` |
| `POST` | `account.zybank_child_login()` | `/api/Account/ZybankChildLogin` |
| `POST` | `account.zybank_request_otp()` | `/api/Account/ZybankRequestOtp` |
| `POST` | `account.zybank_verify_otp()` | `/api/Account/ZybankVerifyOtp` |

## AutomatedActionSettings  — `client.automated_action_settings`  (4)

| متد | تابع پایتون | مسیر |
|---|---|---|
| `GET` | `automated_action_settings.get_automated_actions_deposits_for_destination()` | `/api/AutomatedActionSettings/GetAutomatedActionsDepositsForDestination` |
| `GET` | `automated_action_settings.get_automated_actions_for_destination()` | `/api/AutomatedActionSettings/GetAutomatedActionsForDestination` |
| `POST` | `automated_action_settings.create()` | `/api/AutomatedActionSettings/Create` |
| `POST` | `automated_action_settings.deactive()` | `/api/AutomatedActionSettings/Deactive` |

## BaseInfo  — `client.base_info`  (22)

| متد | تابع پایتون | مسیر |
|---|---|---|
| `GET` | `base_info.application_introducing()` | `/api/BaseInfo/ApplicationIntroducing` |
| `GET` | `base_info.get_accessory_info()` | `/api/BaseInfo/GetAccessoryInfo` |
| `GET` | `base_info.get_adulthood_guide()` | `/api/BaseInfo/GetAdulthoodGuide` |
| `GET` | `base_info.get_all_campaign()` | `/api/BaseInfo/GetAllCampaign` |
| `GET` | `base_info.get_application_features_info()` | `/api/BaseInfo/GetApplicationFeaturesInfo` |
| `GET` | `base_info.get_application_info()` | `/api/BaseInfo/GetApplicationInfo` |
| `GET` | `base_info.get_banner()` | `/api/BaseInfo/GetBanner` |
| `GET` | `base_info.get_card_type_guide()` | `/api/BaseInfo/GetCardTypeGuide` |
| `GET` | `base_info.get_faq()` | `/api/BaseInfo/GetFaq` |
| `GET` | `base_info.get_faq_by_taxonomy()` | `/api/BaseInfo/GetFaqByTaxonomy` |
| `GET` | `base_info.get_faq_category()` | `/api/BaseInfo/GetFaqCategory` |
| `GET` | `base_info.get_faq_taxonomy()` | `/api/BaseInfo/GetFaqTaxonomy` |
| `GET` | `base_info.get_faq_taxonomy_by_category()` | `/api/BaseInfo/GetFaqTaxonomyByCategory` |
| `GET` | `base_info.get_guide_info()` | `/api/BaseInfo/GetGuideInfo` |
| `GET` | `base_info.get_health_services()` | `/api/BaseInfo/GetHealthServices` |
| `GET` | `base_info.get_investment_guide()` | `/api/BaseInfo/GetInvestmentGuide` |
| `GET` | `base_info.get_piggy_guide()` | `/api/BaseInfo/GetPiggyGuide` |
| `GET` | `base_info.get_rules()` | `/api/BaseInfo/GetRules` |
| `POST` | `base_info.bookmark_cms_content()` | `/api/BaseInfo/BookmarkCmsContent` |
| `POST` | `base_info.get_accessory_info_2()` | `/api/BaseInfo/GetAccessoryInfo` |
| `POST` | `base_info.like_cms_content()` | `/api/BaseInfo/LikeCmsContent` |
| `POST` | `base_info.rate_cms_content()` | `/api/BaseInfo/RateCmsContent` |

## Card  — `client.card`  (18)

| متد | تابع پایتون | مسیر |
|---|---|---|
| `GET` | `card.get_all_child_cards()` | `/api/Card/GetAllChildCards` |
| `GET` | `card.get_allowed_group_card()` | `/api/Card/GetAllowedGroupCard` |
| `GET` | `card.get_base_card_info()` | `/api/Card/GetBaseCardInfo` |
| `GET` | `card.get_card_design()` | `/api/Card/GetCardDesign` |
| `GET` | `card.get_card_issuance_eligibility()` | `/api/Card/GetCardIssuanceEligibility` |
| `GET` | `card.get_eligible_card_type()` | `/api/Card/GetEligibleCardType` |
| `GET` | `card.get_user_card_request_info()` | `/api/Card/GetUserCardRequestInfo` |
| `POST` | `card.add_user_card_request_info()` | `/api/Card/AddUserCardRequestInfo` |
| `POST` | `card.change_card_pin()` | `/api/Card/ChangeCardPin` |
| `POST` | `card.change_card_pin_by_user()` | `/api/Card/ChangeCardPinByUser` |
| `POST` | `card.disable_card()` | `/api/Card/DisableCard` |
| `POST` | `card.generate_encrypted_accessory_redirect_url()` | `/api/Card/GenerateEncryptedAccessoryRedirectUrl` |
| `POST` | `card.issue_child_card()` | `/api/Card/IssueChildCard` |
| `POST` | `card.issue_logical_and_physical_card()` | `/api/Card/IssueLogicalAndPhysicalCard` |
| `POST` | `card.issue_logical_and_physical_replica_card()` | `/api/Card/IssueLogicalAndPhysicalReplicaCard` |
| `POST` | `card.issue_physical_card()` | `/api/Card/IssuePhysicalCard` |
| `POST` | `card.request_activation()` | `/api/Card/RequestActivation` |
| `POST` | `card.verify_activation()` | `/api/Card/VerifyActivation` |

## Chat  — `client.chat`  (3)

| متد | تابع پایتون | مسیر |
|---|---|---|
| `GET` | `chat.update_thread()` | `/api/Chat/UpdateThread` |
| `POST` | `chat.create_thread()` | `/api/Chat/CreateThread` |
| `POST` | `chat.update_thread_title()` | `/api/Chat/UpdateThreadTitle` |

## ChatSurvey  — `client.chat_survey`  (2)

| متد | تابع پایتون | مسیر |
|---|---|---|
| `GET` | `chat_survey.get_chat_survey()` | `/api/ChatSurvey/GetChatSurvey` |
| `POST` | `chat_survey.add_rate()` | `/api/ChatSurvey/AddRate` |

## Delivery  — `client.delivery`  (5)

| متد | تابع پایتون | مسیر |
|---|---|---|
| `GET` | `delivery.get_address_by_postal_code()` | `/api/Delivery/GetAddressByPostalCode` |
| `GET` | `delivery.get_card_order()` | `/api/Delivery/GetCardOrder` |
| `POST` | `delivery.change_order_delivery_status()` | `/api/Delivery/ChangeOrderDeliveryStatus` |
| `POST` | `delivery.create_new_order_for_returned_order()` | `/api/Delivery/CreateNewOrderForReturnedOrder` |
| `POST` | `delivery.generate_encrypted_accessory_tracking_redirect_url()` | `/api/Delivery/GenerateEncryptedAccessoryTrackingRedirectUrl` |

## Family  — `client.family`  (20)

| متد | تابع پایتون | مسیر |
|---|---|---|
| `GET` | `family.get_child_inquiries()` | `/api/Family/GetChildInquiries` |
| `GET` | `family.get_child_profile_data()` | `/api/Family/GetChildProfileData` |
| `GET` | `family.get_child_sayyah()` | `/api/Family/GetChildSayyah` |
| `GET` | `family.get_my_family_relations()` | `/api/Family/GetMyFamilyRelations` |
| `POST` | `family.add_spouse()` | `/api/Family/AddSpouse` |
| `POST` | `family.authorize_child()` | `/api/Family/AuthorizeChild` |
| `POST` | `family.child_sayyah_resend_otp()` | `/api/Family/ChildSayyahResendOtp` |
| `POST` | `family.child_sayyah_verify_otp()` | `/api/Family/ChildSayyahVerifyOtp` |
| `POST` | `family.create_child()` | `/api/Family/CreateChild` |
| `POST` | `family.create_child_deposit_account()` | `/api/Family/CreateChildDepositAccount` |
| `POST` | `family.create_digital_account_for_child()` | `/api/Family/CreateDigitalAccountForChild` |
| `POST` | `family.deactive_child()` | `/api/Family/DeactiveChild` |
| `POST` | `family.grant_permission()` | `/api/Family/GrantPermission` |
| `POST` | `family.prepare_for_child_authorization()` | `/api/Family/PrepareForChildAuthorization` |
| `POST` | `family.reject_permission()` | `/api/Family/RejectPermission` |
| `POST` | `family.request_permission()` | `/api/Family/RequestPermission` |
| `POST` | `family.retry_to_create_digital_account()` | `/api/Family/RetryToCreateDigitalAccount` |
| `POST` | `family.update_child()` | `/api/Family/UpdateChild` |
| `POST` | `family.update_profile_image_of_child()` | `/api/Family/UpdateProfileImageOfChild` |
| `POST` | `family.verify_parent_child_relationships()` | `/api/Family/VerifyParentChildRelationships` |

## HealthInsurancePlan  — `client.health_insurance_plan`  (4)

| متد | تابع پایتون | مسیر |
|---|---|---|
| `GET` | `health_insurance_plan.get_all()` | `/api/HealthInsurancePlan/GetAll` |
| `GET` | `health_insurance_plan.get_by_id()` | `/api/HealthInsurancePlan/GetById` |
| `GET` | `health_insurance_plan.get_subscriptions()` | `/api/HealthInsurancePlan/GetSubscriptions` |
| `POST` | `health_insurance_plan.subscribe()` | `/api/HealthInsurancePlan/Subscribe` |

## Loan  — `client.loan`  (9)

| متد | تابع پایتون | مسیر |
|---|---|---|
| `GET` | `loan.calculate_installments()` | `/api/Loan/CalculateInstallments` |
| `GET` | `loan.get_all_my_children_loans()` | `/api/Loan/GetAllMyChildrenLoans` |
| `GET` | `loan.get_available_loan()` | `/api/Loan/GetAvailableLoan` |
| `GET` | `loan.get_loan_item_invoice_list()` | `/api/Loan/GetLoanItemInvoiceList` |
| `GET` | `loan.get_my_children_loan_installments()` | `/api/Loan/GetMyChildrenLoanInstallments` |
| `GET` | `loan.get_open_subscription_for_my_child()` | `/api/Loan/GetOpenSubscriptionForMyChild` |
| `GET` | `loan.loan_calculator()` | `/api/Loan/LoanCalculator` |
| `POST` | `loan.loan_pre_settlement()` | `/api/Loan/LoanPreSettlement` |
| `POST` | `loan.pay_installment()` | `/api/Loan/PayInstallment` |

## LoanContract  — `client.loan_contract`  (7)

| متد | تابع پایتون | مسیر |
|---|---|---|
| `GET` | `loan_contract.get_agreements()` | `/api/LoanContract/GetAgreements` |
| `GET` | `loan_contract.get_loan_contracts_summary()` | `/api/LoanContract/GetLoanContractsSummary` |
| `GET` | `loan_contract.get_my_children_loan_contract_subscription()` | `/api/LoanContract/GetMyChildrenLoanContractSubscription` |
| `POST` | `loan_contract.add_user_to_loan_contract()` | `/api/LoanContract/AddUserToLoanContract` |
| `POST` | `loan_contract.confirm_agreements()` | `/api/LoanContract/ConfirmAgreements` |
| `POST` | `loan_contract.remove_user_from_loan_contract()` | `/api/LoanContract/RemoveUserFromLoanContract` |
| `POST` | `loan_contract.verify_agreements()` | `/api/LoanContract/VerifyAgreements` |

## LoanInquiry  — `client.loan_inquiry`  (2)

| متد | تابع پایتون | مسیر |
|---|---|---|
| `GET` | `loan_inquiry.get_status()` | `/api/LoanInquiry/GetStatus` |
| `POST` | `loan_inquiry.inquiry_request()` | `/api/LoanInquiry/InquiryRequest` |

## Locale  — `client.locale`  (2)

| متد | تابع پایتون | مسیر |
|---|---|---|
| `GET` | `locale.get_cities()` | `/api/Locale/GetCities` |
| `GET` | `locale.get_states()` | `/api/Locale/GetStates` |

## LongTermDeposit  — `client.long_term_deposit`  (4)

| متد | تابع پایتون | مسیر |
|---|---|---|
| `GET` | `long_term_deposit.get_deposit_transactions()` | `/api/LongTermDeposit/GetDepositTransactions` |
| `POST` | `long_term_deposit.create_for_child_from_parent_wallet()` | `/api/LongTermDeposit/CreateForChildFromParentWallet` |
| `POST` | `long_term_deposit.transfer_from_deposit_to_child_wallet()` | `/api/LongTermDeposit/TransferFromDepositToChildWallet` |
| `POST` | `long_term_deposit.transfer_from_my_wallet_to_deposit()` | `/api/LongTermDeposit/TransferFromMyWalletToDeposit` |

## Lottery  — `client.lottery`  (3)

| متد | تابع پایتون | مسیر |
|---|---|---|
| `GET` | `lottery.get_all_lotteries()` | `/api/Lottery/GetAllLotteries` |
| `GET` | `lottery.get_rewards_of_lottery()` | `/api/Lottery/GetRewardsOfLottery` |
| `GET` | `lottery.get_winners()` | `/api/Lottery/GetWinners` |

## Message  — `client.message`  (2)

| متد | تابع پایتون | مسیر |
|---|---|---|
| `GET` | `message.get_user_message()` | `/api/Message/GetUserMessage` |
| `POST` | `message.see()` | `/api/Message/See` |

## ParentingContent  — `client.parenting_content`  (14)

| متد | تابع پایتون | مسیر |
|---|---|---|
| `GET` | `parenting_content.can_user_ask_question()` | `/api/ParentingContent/CanUserAskQuestion` |
| `GET` | `parenting_content.get_age_related_suggested_contents()` | `/api/ParentingContent/GetAgeRelatedSuggestedContents` |
| `GET` | `parenting_content.get_all_questions_list()` | `/api/ParentingContent/GetAllQuestionsList` |
| `GET` | `parenting_content.get_all_story_list()` | `/api/ParentingContent/GetAllStoryList` |
| `GET` | `parenting_content.get_my_bookmarked_questions()` | `/api/ParentingContent/GetMyBookmarkedQuestions` |
| `GET` | `parenting_content.get_my_bookmarked_suggested_contents()` | `/api/ParentingContent/GetMyBookmarkedSuggestedContents` |
| `GET` | `parenting_content.get_my_questions_list()` | `/api/ParentingContent/GetMyQuestionsList` |
| `GET` | `parenting_content.get_parenting_categories()` | `/api/ParentingContent/GetParentingCategories` |
| `GET` | `parenting_content.get_question_by_id()` | `/api/ParentingContent/GetQuestionById` |
| `GET` | `parenting_content.get_question_promotion_models()` | `/api/ParentingContent/GetQuestionPromotionModels` |
| `GET` | `parenting_content.get_story_by_id()` | `/api/ParentingContent/GetStoryById` |
| `GET` | `parenting_content.get_suggested_content_by_id()` | `/api/ParentingContent/GetSuggestedContentById` |
| `GET` | `parenting_content.get_suggested_contents()` | `/api/ParentingContent/GetSuggestedContents` |
| `POST` | `parenting_content.ask_question()` | `/api/ParentingContent/AskQuestion` |

## Piggy  — `client.piggy`  (13)

| متد | تابع پایتون | مسیر |
|---|---|---|
| `GET` | `piggy.get_account_bill()` | `/api/Piggy/GetAccountBill` |
| `GET` | `piggy.get_child_piggy()` | `/api/Piggy/GetChildPiggy` |
| `GET` | `piggy.get_credit()` | `/api/Piggy/GetCredit` |
| `GET` | `piggy.get_icons()` | `/api/Piggy/GetIcons` |
| `GET` | `piggy.get_lottery_piggy_score()` | `/api/Piggy/GetLotteryPiggyScore` |
| `GET` | `piggy.get_my_children_piggies()` | `/api/Piggy/GetMyChildrenPiggies` |
| `GET` | `piggy.get_piggy_by_id()` | `/api/Piggy/GetPiggyById` |
| `POST` | `piggy.break_()` | `/api/Piggy/Break` |
| `POST` | `piggy.create_child_piggy()` | `/api/Piggy/CreateChildPiggy` |
| `POST` | `piggy.create_lottery_piggy_for_child()` | `/api/Piggy/CreateLotteryPiggyForChild` |
| `POST` | `piggy.deposit()` | `/api/Piggy/Deposit` |
| `POST` | `piggy.update()` | `/api/Piggy/Update` |
| `POST` | `piggy.verify_deposit()` | `/api/Piggy/VerifyDeposit` |

## Referrer  — `client.referrer`  (7)

| متد | تابع پایتون | مسیر |
|---|---|---|
| `GET` | `referrer.get_my_referrers()` | `/api/Referrer/GetMyReferrers` |
| `GET` | `referrer.get_referrer_of_user()` | `/api/Referrer/GetReferrerOfUser` |
| `GET` | `referrer.get_referrer_reward_info_of_user()` | `/api/Referrer/GetReferrerRewardInfoOfUser` |
| `GET` | `referrer.get_referrer_steps_info()` | `/api/Referrer/GetReferrerStepsInfo` |
| `POST` | `referrer.add_referrer()` | `/api/Referrer/AddReferrer` |
| `POST` | `referrer.create_with_user_token()` | `/api/Referrer/CreateWithUserToken` |
| `POST` | `referrer.register_gift_code()` | `/api/Referrer/RegisterGiftCode` |

## ShopCenter  — `client.shop_center`  (8)

| متد | تابع پایتون | مسیر |
|---|---|---|
| `GET` | `shop_center.get_branch_by_id()` | `/api/ShopCenter/GetBranchById` |
| `GET` | `shop_center.get_branches()` | `/api/ShopCenter/GetBranches` |
| `GET` | `shop_center.get_preregister_one_click_product()` | `/api/ShopCenter/GetPreregisterOneClickProduct` |
| `GET` | `shop_center.get_product_to_sell()` | `/api/ShopCenter/GetProductToSell` |
| `POST` | `shop_center.buy_one_click_product()` | `/api/ShopCenter/BuyOneClickProduct` |
| `POST` | `shop_center.cancel_preregister_one_click_product()` | `/api/ShopCenter/CancelPreregisterOneClickProduct` |
| `POST` | `shop_center.preregister_one_click_product()` | `/api/ShopCenter/PreregisterOneClickProduct` |
| `POST` | `shop_center.verify_block_credit_for_one_click()` | `/api/ShopCenter/VerifyBlockCreditForOneClick` |

## Social  — `client.social`  (2)

| متد | تابع پایتون | مسیر |
|---|---|---|
| `GET` | `social.get_received_relation_requests()` | `/api/Social/GetReceivedRelationRequests` |
| `POST` | `social.accept()` | `/api/Social/Accept` |

## System  — `client.system`  (1)

| متد | تابع پایتون | مسیر |
|---|---|---|
| `GET` | `system.is_services_faulty()` | `/api/System/IsServicesFaulty` |

## UserAddress  — `client.user_address`  (5)

| متد | تابع پایتون | مسیر |
|---|---|---|
| `GET` | `user_address.check_residence()` | `/api/UserAddress/CheckResidence` |
| `GET` | `user_address.get_address()` | `/api/UserAddress/GetAddress` |
| `POST` | `user_address.create_address()` | `/api/UserAddress/CreateAddress` |
| `POST` | `user_address.delete_address()` | `/api/UserAddress/DeleteAddress` |
| `POST` | `user_address.update_address()` | `/api/UserAddress/UpdateAddress` |

## Wallet  — `client.wallet`  (15)

| متد | تابع پایتون | مسیر |
|---|---|---|
| `GET` | `wallet.get_child_wallet_account_bill()` | `/api/Wallet/GetChildWalletAccountBill` |
| `GET` | `wallet.get_child_wallet_credit()` | `/api/Wallet/GetChildWalletCredit` |
| `GET` | `wallet.get_child_wallet_credit_aggregator()` | `/api/Wallet/GetChildWalletCreditAggregator` |
| `GET` | `wallet.get_family_wallet_account_bill()` | `/api/Wallet/GetFamilyWalletAccountBill` |
| `GET` | `wallet.get_my_wallet_account_bill()` | `/api/Wallet/GetMyWalletAccountBill` |
| `GET` | `wallet.get_my_wallet_credit()` | `/api/Wallet/GetMyWalletCredit` |
| `POST` | `wallet.confirm_permission()` | `/api/Wallet/ConfirmPermission` |
| `POST` | `wallet.deposit()` | `/api/Wallet/Deposit` |
| `POST` | `wallet.grant_my_child_permission()` | `/api/Wallet/GrantMyChildPermission` |
| `POST` | `wallet.is_exist_permission()` | `/api/Wallet/IsExistPermission` |
| `POST` | `wallet.request_permission()` | `/api/Wallet/RequestPermission` |
| `POST` | `wallet.transfer_all_credit_to_parent_from_child_wallet()` | `/api/Wallet/TransferAllCreditToParentFromChildWallet` |
| `POST` | `wallet.transfer_to_parent_from_child_wallet()` | `/api/Wallet/TransferToParentFromChildWallet` |
| `POST` | `wallet.transfer_to_relation()` | `/api/Wallet/TransferToRelation` |
| `POST` | `wallet.verify_transfer_to_relation()` | `/api/Wallet/VerifyTransferToRelation` |

## Attachment  — `client.attachment`  (1)

| متد | تابع پایتون | مسیر |
|---|---|---|
| `POST` | `attachment.prepare_for_authorization()` | `/api/Attachment/PrepareForAuthorization` |

## ClientMessage  — `client.client_message`  (1)

| متد | تابع پایتون | مسیر |
|---|---|---|
| `POST` | `client_message.create()` | `/api/ClientMessage/Create` |

## Device  — `client.device`  (4)

| متد | تابع پایتون | مسیر |
|---|---|---|
| `POST` | `device.foreign_service_auto_login()` | `/api/Device/ForeignServiceAutoLogin` |
| `POST` | `device.handshake()` | `/api/Device/Handshake` |
| `POST` | `device.register()` | `/api/Device/Register` |
| `POST` | `device.zybank_handshake()` | `/api/Device/ZybankHandshake` |

## Encryption  — `client.encryption`  (1)

| متد | تابع پایتون | مسیر |
|---|---|---|
| `POST` | `encryption.encrypt()` | `/api/Encryption/Encrypt` |

## VideoBanking  — `client.video_banking`  (1)

| متد | تابع پایتون | مسیر |
|---|---|---|
| `POST` | `video_banking.get_video_banking_link()` | `/api/VideoBanking/GetVideoBankingLink` |
