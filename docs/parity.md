# BloodGram parity

Status values: `todo`, `wip`, `written` (the code is there and type-checks, but no test calls it), `done`, `tested` (done and covered by tests), `skip` (with a reason).
`tested` for client methods means against scripted answers; nothing has been sent to Telegram yet.
`tested` for the Bot API means that a generated test encodes and decodes it; no request has been sent to Telegram yet. Phase numbers refer to [plan.md](plan.md).

Sources and licences are in [research.md](research.md). Names only are listed; no code or documentation text was copied.

## Summary

| Area | Items | Phase |
|---|---|---|
| Bot API 10.5 methods | 194 | 2 |
| Bot API 10.5 types | 426 | 2 |
| TL constructors, layer 238 (TDLib) | 1803 | 4 |
| TL functions, layer 238 (TDLib) | 913 | 4 |
| Kurigram high-level method files | 476 | 6 |

## Bot API methods

| Method | Section | Status |
|---|---|---|
| `getUpdates` | Getting updates | tested |
| `setWebhook` | Getting updates | tested |
| `deleteWebhook` | Getting updates | tested |
| `getWebhookInfo` | Getting updates | tested |
| `getMe` | Available methods | tested |
| `logOut` | Available methods | tested |
| `close` | Available methods | tested |
| `sendMessage` | Available methods | tested |
| `forwardMessage` | Available methods | tested |
| `forwardMessages` | Available methods | tested |
| `copyMessage` | Available methods | tested |
| `copyMessages` | Available methods | tested |
| `sendPhoto` | Available methods | tested |
| `sendLivePhoto` | Available methods | tested |
| `sendAudio` | Available methods | tested |
| `sendDocument` | Available methods | tested |
| `sendVideo` | Available methods | tested |
| `sendAnimation` | Available methods | tested |
| `sendVoice` | Available methods | tested |
| `sendVideoNote` | Available methods | tested |
| `sendWidget` | Available methods | tested |
| `sendSharedWidget` | Available methods | tested |
| `sendPaidMedia` | Available methods | tested |
| `sendMediaGroup` | Available methods | tested |
| `sendLocation` | Available methods | tested |
| `sendVenue` | Available methods | tested |
| `sendContact` | Available methods | tested |
| `sendPoll` | Available methods | tested |
| `sendChecklist` | Available methods | tested |
| `sendDice` | Available methods | tested |
| `sendMessageDraft` | Available methods | tested |
| `sendChatAction` | Available methods | tested |
| `setMessageReaction` | Available methods | tested |
| `getUserProfilePhotos` | Available methods | tested |
| `getUserProfileAudios` | Available methods | tested |
| `setUserEmojiStatus` | Available methods | tested |
| `getFile` | Available methods | tested |
| `banChatMember` | Available methods | tested |
| `unbanChatMember` | Available methods | tested |
| `restrictChatMember` | Available methods | tested |
| `promoteChatMember` | Available methods | tested |
| `setChatAdministratorCustomTitle` | Available methods | tested |
| `setChatMemberTag` | Available methods | tested |
| `banChatSenderChat` | Available methods | tested |
| `unbanChatSenderChat` | Available methods | tested |
| `setChatPermissions` | Available methods | tested |
| `exportChatInviteLink` | Available methods | tested |
| `createChatInviteLink` | Available methods | tested |
| `editChatInviteLink` | Available methods | tested |
| `createChatSubscriptionInviteLink` | Available methods | tested |
| `editChatSubscriptionInviteLink` | Available methods | tested |
| `revokeChatInviteLink` | Available methods | tested |
| `approveChatJoinRequest` | Available methods | tested |
| `declineChatJoinRequest` | Available methods | tested |
| `answerChatJoinRequestQuery` | Available methods | tested |
| `sendChatJoinRequestWebApp` | Available methods | tested |
| `setChatPhoto` | Available methods | tested |
| `deleteChatPhoto` | Available methods | tested |
| `setChatTitle` | Available methods | tested |
| `setChatDescription` | Available methods | tested |
| `pinChatMessage` | Available methods | tested |
| `unpinChatMessage` | Available methods | tested |
| `unpinAllChatMessages` | Available methods | tested |
| `leaveChat` | Available methods | tested |
| `getChat` | Available methods | tested |
| `getChatAdministrators` | Available methods | tested |
| `getChatMemberCount` | Available methods | tested |
| `getChatMember` | Available methods | tested |
| `getChatShareThemeBackdrops` | Available methods | tested |
| `getUserPersonalChatMessages` | Available methods | tested |
| `setChatStickerSet` | Available methods | tested |
| `deleteChatStickerSet` | Available methods | tested |
| `getForumTopicIconStickers` | Available methods | tested |
| `createForumTopic` | Available methods | tested |
| `editForumTopic` | Available methods | tested |
| `closeForumTopic` | Available methods | tested |
| `reopenForumTopic` | Available methods | tested |
| `deleteForumTopic` | Available methods | tested |
| `unpinAllForumTopicMessages` | Available methods | tested |
| `editGeneralForumTopic` | Available methods | tested |
| `closeGeneralForumTopic` | Available methods | tested |
| `reopenGeneralForumTopic` | Available methods | tested |
| `hideGeneralForumTopic` | Available methods | tested |
| `unhideGeneralForumTopic` | Available methods | tested |
| `unpinAllGeneralForumTopicMessages` | Available methods | tested |
| `answerCallbackQuery` | Available methods | tested |
| `answerWidgetQuery` | Available methods | tested |
| `answerGuestQuery` | Available methods | tested |
| `getUserChatBoosts` | Available methods | tested |
| `getBusinessConnection` | Available methods | tested |
| `getManagedBotToken` | Available methods | tested |
| `replaceManagedBotToken` | Available methods | tested |
| `getManagedBotAccessSettings` | Available methods | tested |
| `setManagedBotAccessSettings` | Available methods | tested |
| `setMySettings` | Available methods | tested |
| `setMyCommands` | Available methods | tested |
| `deleteMyCommands` | Available methods | tested |
| `getMyCommands` | Available methods | tested |
| `setMyName` | Available methods | tested |
| `getMyName` | Available methods | tested |
| `setMyDescription` | Available methods | tested |
| `getMyDescription` | Available methods | tested |
| `setMyShortDescription` | Available methods | tested |
| `getMyShortDescription` | Available methods | tested |
| `setMyProfilePhoto` | Available methods | tested |
| `removeMyProfilePhoto` | Available methods | tested |
| `setChatMenuButton` | Available methods | tested |
| `getChatMenuButton` | Available methods | tested |
| `setMyDefaultAdministratorRights` | Available methods | tested |
| `getMyDefaultAdministratorRights` | Available methods | tested |
| `getAvailableGifts` | Available methods | tested |
| `sendGift` | Available methods | tested |
| `giftPremiumSubscription` | Available methods | tested |
| `verifyUser` | Available methods | tested |
| `verifyChat` | Available methods | tested |
| `removeUserVerification` | Available methods | tested |
| `removeChatVerification` | Available methods | tested |
| `readBusinessMessage` | Available methods | tested |
| `deleteBusinessMessages` | Available methods | tested |
| `setBusinessAccountName` | Available methods | tested |
| `setBusinessAccountUsername` | Available methods | tested |
| `setBusinessAccountBio` | Available methods | tested |
| `setBusinessAccountProfilePhoto` | Available methods | tested |
| `removeBusinessAccountProfilePhoto` | Available methods | tested |
| `setBusinessAccountGiftSettings` | Available methods | tested |
| `getBusinessAccountStarBalance` | Available methods | tested |
| `transferBusinessAccountStars` | Available methods | tested |
| `getBusinessAccountGifts` | Available methods | tested |
| `getUserGifts` | Available methods | tested |
| `getChatGifts` | Available methods | tested |
| `getUniqueGift` | Available methods | tested |
| `convertGiftToStars` | Available methods | tested |
| `upgradeGift` | Available methods | tested |
| `transferGift` | Available methods | tested |
| `deleteBusinessAccountGift` | Available methods | tested |
| `postStory` | Available methods | tested |
| `repostStory` | Available methods | tested |
| `editStory` | Available methods | tested |
| `deleteStory` | Available methods | tested |
| `answerWebAppQuery` | Available methods | tested |
| `savePreparedInlineMessage` | Available methods | tested |
| `savePreparedKeyboardButton` | Available methods | tested |
| `editMessageText` | Updating messages | tested |
| `editMessageCaption` | Updating messages | tested |
| `editMessageMedia` | Updating messages | tested |
| `editMessageLiveLocation` | Updating messages | tested |
| `stopMessageLiveLocation` | Updating messages | tested |
| `editMessageChecklist` | Updating messages | tested |
| `editMessageWidgetData` | Updating messages | tested |
| `editSharedWidgetData` | Updating messages | tested |
| `editMessageReplyMarkup` | Updating messages | tested |
| `stopPoll` | Updating messages | tested |
| `editEphemeralMessageText` | Updating messages | tested |
| `editEphemeralMessageMedia` | Updating messages | tested |
| `editEphemeralMessageCaption` | Updating messages | tested |
| `editEphemeralMessageReplyMarkup` | Updating messages | tested |
| `approveSuggestedPost` | Updating messages | tested |
| `declineSuggestedPost` | Updating messages | tested |
| `deleteMessage` | Updating messages | tested |
| `deleteMessages` | Updating messages | tested |
| `deleteEphemeralMessage` | Updating messages | tested |
| `deleteMessageReaction` | Updating messages | tested |
| `deleteAllMessageReactions` | Updating messages | tested |
| `sendSticker` | Stickers | tested |
| `getStickerSet` | Stickers | tested |
| `getCustomEmojiStickers` | Stickers | tested |
| `uploadStickerFile` | Stickers | tested |
| `createNewStickerSet` | Stickers | tested |
| `addStickerToSet` | Stickers | tested |
| `setStickerPositionInSet` | Stickers | tested |
| `deleteStickerFromSet` | Stickers | tested |
| `replaceStickerInSet` | Stickers | tested |
| `setStickerEmojiList` | Stickers | tested |
| `setStickerKeywords` | Stickers | tested |
| `setStickerMaskPosition` | Stickers | tested |
| `setStickerSetTitle` | Stickers | tested |
| `setStickerSetThumbnail` | Stickers | tested |
| `setCustomEmojiStickerSetThumbnail` | Stickers | tested |
| `deleteStickerSet` | Stickers | tested |
| `sendRichMessage` | Rich messages | tested |
| `sendRichMessageDraft` | Rich messages | tested |
| `answerInlineQuery` | Inline mode | tested |
| `sendInvoice` | Payments | tested |
| `createInvoiceLink` | Payments | tested |
| `answerShippingQuery` | Payments | tested |
| `answerPreCheckoutQuery` | Payments | tested |
| `getMyStarBalance` | Payments | tested |
| `getStarTransactions` | Payments | tested |
| `refundStarPayment` | Payments | tested |
| `editUserStarSubscription` | Payments | tested |
| `setPassportDataErrors` | Telegram Passport | tested |
| `sendGame` | Games | tested |
| `setGameScore` | Games | tested |
| `getGameHighScores` | Games | tested |

## Bot API types

| Type | Section | Status |
|---|---|---|
| `Update` | Getting updates | tested |
| `WebhookInfo` | Getting updates | tested |
| `BotFullInfo` | Available types | tested |
| `User` | Available types | tested |
| `Chat` | Available types | tested |
| `ChatFullInfo` | Available types | tested |
| `Message` | Available types | tested |
| `MessageId` | Available types | tested |
| `InaccessibleMessage` | Available types | tested |
| `MaybeInaccessibleMessage` | Available types | tested |
| `MessageEntity` | Available types | tested |
| `TextQuote` | Available types | tested |
| `ExternalReplyInfo` | Available types | tested |
| `ReplyParameters` | Available types | tested |
| `EphemeralMessageParameters` | Available types | tested |
| `MessageOrigin` | Available types | tested |
| `MessageOriginUser` | Available types | tested |
| `MessageOriginHiddenUser` | Available types | tested |
| `MessageOriginChat` | Available types | tested |
| `MessageOriginChannel` | Available types | tested |
| `PhotoSize` | Available types | tested |
| `Animation` | Available types | tested |
| `Audio` | Available types | tested |
| `Document` | Available types | tested |
| `LivePhoto` | Available types | tested |
| `Story` | Available types | tested |
| `VideoQuality` | Available types | tested |
| `Video` | Available types | tested |
| `VideoNote` | Available types | tested |
| `Voice` | Available types | tested |
| `Widget` | Available types | tested |
| `PaidMediaInfo` | Available types | tested |
| `PaidMedia` | Available types | tested |
| `PaidMediaLivePhoto` | Available types | tested |
| `PaidMediaPhoto` | Available types | tested |
| `PaidMediaPreview` | Available types | tested |
| `PaidMediaVideo` | Available types | tested |
| `Contact` | Available types | tested |
| `Dice` | Available types | tested |
| `Link` | Available types | tested |
| `PollMedia` | Available types | tested |
| `InputPollMedia` | Available types | tested |
| `InputPollOptionMedia` | Available types | tested |
| `PollOption` | Available types | tested |
| `InputPollOption` | Available types | tested |
| `PollAnswer` | Available types | tested |
| `Poll` | Available types | tested |
| `ChecklistTask` | Available types | tested |
| `Checklist` | Available types | tested |
| `InputChecklistTask` | Available types | tested |
| `InputChecklist` | Available types | tested |
| `Location` | Available types | tested |
| `Venue` | Available types | tested |
| `WebAppData` | Available types | tested |
| `ProximityAlertTriggered` | Available types | tested |
| `MessageAutoDeleteTimerChanged` | Available types | tested |
| `ManagedBotCreated` | Available types | tested |
| `ManagedBotUpdated` | Available types | tested |
| `BotSubscriptionUpdated` | Available types | tested |
| `MessageGenerationStopped` | Available types | tested |
| `PollOptionAdded` | Available types | tested |
| `PollOptionDeleted` | Available types | tested |
| `ChatBoostAdded` | Available types | tested |
| `BackgroundFill` | Available types | tested |
| `BackgroundFillSolid` | Available types | tested |
| `BackgroundFillGradient` | Available types | tested |
| `BackgroundFillFreeformGradient` | Available types | tested |
| `BackgroundType` | Available types | tested |
| `BackgroundTypeFill` | Available types | tested |
| `BackgroundTypeWallpaper` | Available types | tested |
| `BackgroundTypePattern` | Available types | tested |
| `BackgroundTypeChatTheme` | Available types | tested |
| `ChatBackground` | Available types | tested |
| `ChecklistTasksDone` | Available types | tested |
| `ChecklistTasksAdded` | Available types | tested |
| `CommunityChatAdded` | Available types | tested |
| `CommunityChatJoined` | Available types | tested |
| `CommunityChatRemoved` | Available types | tested |
| `ForumTopicCreated` | Available types | tested |
| `ForumTopicClosed` | Available types | tested |
| `ForumTopicEdited` | Available types | tested |
| `ForumTopicReopened` | Available types | tested |
| `GeneralForumTopicHidden` | Available types | tested |
| `GeneralForumTopicUnhidden` | Available types | tested |
| `SharedUser` | Available types | tested |
| `UsersShared` | Available types | tested |
| `ChatShared` | Available types | tested |
| `WriteAccessAllowed` | Available types | tested |
| `VideoChatScheduled` | Available types | tested |
| `VideoChatStarted` | Available types | tested |
| `VideoChatEnded` | Available types | tested |
| `VideoChatParticipantsInvited` | Available types | tested |
| `PaidMessagePriceChanged` | Available types | tested |
| `DirectMessagePriceChanged` | Available types | tested |
| `SuggestedPostApproved` | Available types | tested |
| `SuggestedPostApprovalFailed` | Available types | tested |
| `SuggestedPostDeclined` | Available types | tested |
| `SuggestedPostPaid` | Available types | tested |
| `SuggestedPostRefunded` | Available types | tested |
| `PaidMessagesWaived` | Available types | tested |
| `TonWalletTransfer` | Available types | tested |
| `GiveawayCreated` | Available types | tested |
| `Giveaway` | Available types | tested |
| `GiveawayWinners` | Available types | tested |
| `GiveawayCompleted` | Available types | tested |
| `LinkPreviewOptions` | Available types | tested |
| `SuggestedPostPrice` | Available types | tested |
| `SuggestedPostInfo` | Available types | tested |
| `SuggestedPostParameters` | Available types | tested |
| `DirectMessagesTopic` | Available types | tested |
| `UserProfilePhotos` | Available types | tested |
| `UserProfileAudios` | Available types | tested |
| `File` | Available types | tested |
| `WebAppInfo` | Available types | tested |
| `ReplyKeyboardMarkup` | Available types | tested |
| `KeyboardButton` | Available types | tested |
| `KeyboardButtonRequestUsers` | Available types | tested |
| `KeyboardButtonRequestChat` | Available types | tested |
| `KeyboardButtonRequestManagedBot` | Available types | tested |
| `KeyboardButtonPollType` | Available types | tested |
| `ReplyKeyboardRemove` | Available types | tested |
| `InlineKeyboardMarkup` | Available types | tested |
| `InlineKeyboardButton` | Available types | tested |
| `LoginUrl` | Available types | tested |
| `SwitchInlineQueryChosenChat` | Available types | tested |
| `CopyTextButton` | Available types | tested |
| `DisabledButton` | Available types | tested |
| `CallbackQuery` | Available types | tested |
| `WidgetQueryType` | Available types | tested |
| `WidgetQueryTypeData` | Available types | tested |
| `WidgetQueryTypeSignData` | Available types | tested |
| `WidgetQueryTypeSentTransaction` | Available types | tested |
| `WidgetQueryWallet` | Available types | tested |
| `WidgetQuery` | Available types | tested |
| `SharedWidgetQuery` | Available types | tested |
| `ForceReply` | Available types | tested |
| `Community` | Available types | tested |
| `ChatPhoto` | Available types | tested |
| `ChatInviteLink` | Available types | tested |
| `ChatAdministratorRights` | Available types | tested |
| `ChatMemberUpdated` | Available types | tested |
| `ChatMember` | Available types | tested |
| `ChatMemberOwner` | Available types | tested |
| `ChatMemberAdministrator` | Available types | tested |
| `ChatMemberMember` | Available types | tested |
| `ChatMemberRestricted` | Available types | tested |
| `ChatMemberLeft` | Available types | tested |
| `ChatMemberBanned` | Available types | tested |
| `ChatJoinRequest` | Available types | tested |
| `ChatPermissions` | Available types | tested |
| `Birthdate` | Available types | tested |
| `BusinessIntro` | Available types | tested |
| `BusinessLocation` | Available types | tested |
| `BusinessOpeningHoursInterval` | Available types | tested |
| `BusinessOpeningHours` | Available types | tested |
| `UserRating` | Available types | tested |
| `AreaPosition` | Available types | tested |
| `TonNft` | Available types | tested |
| `TonNftAttribute` | Available types | tested |
| `TonWalletCardSticker` | Available types | tested |
| `TonWalletCard` | Available types | tested |
| `EmojiType` | Available types | tested |
| `EmojiTypeEmoji` | Available types | tested |
| `EmojiTypeCustomEmoji` | Available types | tested |
| `ChatShareTheme` | Available types | tested |
| `ChatShareThemeEmoji` | Available types | tested |
| `ChatShareThemeUniqueGift` | Available types | tested |
| `ChatShareThemeBackdrops` | Available types | tested |
| `ChatShareThemeBackdrop` | Available types | tested |
| `LocationAddress` | Available types | tested |
| `StoryAreaType` | Available types | tested |
| `StoryAreaTypeLocation` | Available types | tested |
| `StoryAreaTypeSuggestedReaction` | Available types | tested |
| `StoryAreaTypeLink` | Available types | tested |
| `StoryAreaTypeWeather` | Available types | tested |
| `StoryAreaTypeUniqueGift` | Available types | tested |
| `StoryArea` | Available types | tested |
| `ChatLocation` | Available types | tested |
| `ReactionType` | Available types | tested |
| `ReactionTypeEmoji` | Available types | tested |
| `ReactionTypeCustomEmoji` | Available types | tested |
| `ReactionTypePaid` | Available types | tested |
| `ReactionCount` | Available types | tested |
| `MessageReactionUpdated` | Available types | tested |
| `MessageReactionCountUpdated` | Available types | tested |
| `ForumTopic` | Available types | tested |
| `GiftBackground` | Available types | tested |
| `Gift` | Available types | tested |
| `Gifts` | Available types | tested |
| `UniqueGiftModel` | Available types | tested |
| `UniqueGiftSymbol` | Available types | tested |
| `UniqueGiftBackdropColors` | Available types | tested |
| `UniqueGiftBackdrop` | Available types | tested |
| `UniqueGiftColors` | Available types | tested |
| `UniqueGift` | Available types | tested |
| `GiftInfo` | Available types | tested |
| `UniqueGiftInfo` | Available types | tested |
| `OwnedGift` | Available types | tested |
| `OwnedGiftRegular` | Available types | tested |
| `OwnedGiftUnique` | Available types | tested |
| `OwnedGifts` | Available types | tested |
| `BotAccessSettings` | Available types | tested |
| `AcceptedGiftTypes` | Available types | tested |
| `StarAmount` | Available types | tested |
| `BotCommand` | Available types | tested |
| `BotCommandScope` | Available types | tested |
| `BotCommandScopeDefault` | Available types | tested |
| `BotCommandScopeAllPrivateChats` | Available types | tested |
| `BotCommandScopeAllGroupChats` | Available types | tested |
| `BotCommandScopeAllChatAdministrators` | Available types | tested |
| `BotCommandScopeChat` | Available types | tested |
| `BotCommandScopeChatAdministrators` | Available types | tested |
| `BotCommandScopeChatMember` | Available types | tested |
| `BotName` | Available types | tested |
| `BotDescription` | Available types | tested |
| `BotShortDescription` | Available types | tested |
| `MenuButton` | Available types | tested |
| `MenuButtonCommands` | Available types | tested |
| `MenuButtonWebApp` | Available types | tested |
| `MenuButtonDefault` | Available types | tested |
| `ChatBoostSource` | Available types | tested |
| `ChatBoostSourcePremium` | Available types | tested |
| `ChatBoostSourceGiftCode` | Available types | tested |
| `ChatBoostSourceGiveaway` | Available types | tested |
| `ChatBoost` | Available types | tested |
| `ChatBoostUpdated` | Available types | tested |
| `ChatBoostRemoved` | Available types | tested |
| `ChatOwnerLeft` | Available types | tested |
| `ChatOwnerChanged` | Available types | tested |
| `UserChatBoosts` | Available types | tested |
| `BusinessBotRights` | Available types | tested |
| `BusinessConnection` | Available types | tested |
| `BusinessMessagesDeleted` | Available types | tested |
| `SentWebAppMessage` | Available types | tested |
| `SentGuestMessage` | Available types | tested |
| `PreparedInlineMessage` | Available types | tested |
| `PreparedKeyboardButton` | Available types | tested |
| `ResponseParameters` | Available types | tested |
| `InputMedia` | Available types | tested |
| `InputMediaAnimation` | Available types | tested |
| `InputMediaAudio` | Available types | tested |
| `InputMediaDocument` | Available types | tested |
| `InputMediaLink` | Available types | tested |
| `InputMediaLivePhoto` | Available types | tested |
| `InputMediaLocation` | Available types | tested |
| `InputMediaPhoto` | Available types | tested |
| `InputMediaSticker` | Available types | tested |
| `InputMediaVenue` | Available types | tested |
| `InputMediaVideo` | Available types | tested |
| `InputMediaVoiceNote` | Available types | tested |
| `InputFile` | Available types | tested |
| `InputPaidMedia` | Available types | tested |
| `InputPaidMediaLivePhoto` | Available types | tested |
| `InputPaidMediaPhoto` | Available types | tested |
| `InputPaidMediaVideo` | Available types | tested |
| `InputProfilePhoto` | Available types | tested |
| `InputProfilePhotoStatic` | Available types | tested |
| `InputProfilePhotoAnimated` | Available types | tested |
| `InputStoryContent` | Available types | tested |
| `InputStoryContentPhoto` | Available types | tested |
| `InputStoryContentVideo` | Available types | tested |
| `Sticker` | Stickers | tested |
| `StickerSet` | Stickers | tested |
| `MaskPosition` | Stickers | tested |
| `InputSticker` | Stickers | tested |
| `RichMessage` | Rich messages | tested |
| `InputRichMessage` | Rich messages | tested |
| `InputRichMessageMedia` | Rich messages | tested |
| `RichMessageButton` | Rich messages | tested |
| `RichText` | Rich messages | tested |
| `RichTextBold` | Rich messages | tested |
| `RichTextItalic` | Rich messages | tested |
| `RichTextUnderline` | Rich messages | tested |
| `RichTextStrikethrough` | Rich messages | tested |
| `RichTextSpoiler` | Rich messages | tested |
| `RichTextDateTime` | Rich messages | tested |
| `RichTextTextMention` | Rich messages | tested |
| `RichTextSubscript` | Rich messages | tested |
| `RichTextSuperscript` | Rich messages | tested |
| `RichTextMarked` | Rich messages | tested |
| `RichTextCode` | Rich messages | tested |
| `RichTextCustomEmoji` | Rich messages | tested |
| `RichTextMathematicalExpression` | Rich messages | tested |
| `RichTextUrl` | Rich messages | tested |
| `RichTextEmailAddress` | Rich messages | tested |
| `RichTextPhoneNumber` | Rich messages | tested |
| `RichTextBankCardNumber` | Rich messages | tested |
| `RichTextTonAddress` | Rich messages | tested |
| `RichTextMention` | Rich messages | tested |
| `RichTextHashtag` | Rich messages | tested |
| `RichTextCashtag` | Rich messages | tested |
| `RichTextBotCommand` | Rich messages | tested |
| `RichTextButton` | Rich messages | tested |
| `RichTextAnchor` | Rich messages | tested |
| `RichTextAnchorLink` | Rich messages | tested |
| `RichTextReference` | Rich messages | tested |
| `RichTextReferenceLink` | Rich messages | tested |
| `RichBlockCaption` | Rich messages | tested |
| `RichBlockTableCell` | Rich messages | tested |
| `RichBlockListItem` | Rich messages | tested |
| `RichBlock` | Rich messages | tested |
| `RichBlockParagraph` | Rich messages | tested |
| `RichBlockSectionHeading` | Rich messages | tested |
| `RichBlockPreformatted` | Rich messages | tested |
| `RichBlockFooter` | Rich messages | tested |
| `RichBlockDivider` | Rich messages | tested |
| `RichBlockMathematicalExpression` | Rich messages | tested |
| `RichBlockAnchor` | Rich messages | tested |
| `RichBlockList` | Rich messages | tested |
| `RichBlockBlockQuotation` | Rich messages | tested |
| `RichBlockExpandableBlockQuotation` | Rich messages | tested |
| `RichBlockPullQuotation` | Rich messages | tested |
| `RichBlockCollage` | Rich messages | tested |
| `RichBlockSlideshow` | Rich messages | tested |
| `RichBlockTable` | Rich messages | tested |
| `RichBlockDetails` | Rich messages | tested |
| `RichBlockMap` | Rich messages | tested |
| `RichBlockButtons` | Rich messages | tested |
| `RichBlockAnimation` | Rich messages | tested |
| `RichBlockAudio` | Rich messages | tested |
| `RichBlockDocument` | Rich messages | tested |
| `RichBlockPhoto` | Rich messages | tested |
| `RichBlockVideo` | Rich messages | tested |
| `RichBlockVoiceNote` | Rich messages | tested |
| `RichBlockThinking` | Rich messages | tested |
| `InputRichBlockListItem` | Rich messages | tested |
| `InputRichBlock` | Rich messages | tested |
| `InputRichBlockParagraph` | Rich messages | tested |
| `InputRichBlockSectionHeading` | Rich messages | tested |
| `InputRichBlockPreformatted` | Rich messages | tested |
| `InputRichBlockFooter` | Rich messages | tested |
| `InputRichBlockDivider` | Rich messages | tested |
| `InputRichBlockMathematicalExpression` | Rich messages | tested |
| `InputRichBlockAnchor` | Rich messages | tested |
| `InputRichBlockList` | Rich messages | tested |
| `InputRichBlockBlockQuotation` | Rich messages | tested |
| `InputRichBlockExpandableBlockQuotation` | Rich messages | tested |
| `InputRichBlockPullQuotation` | Rich messages | tested |
| `InputRichBlockCollage` | Rich messages | tested |
| `InputRichBlockSlideshow` | Rich messages | tested |
| `InputRichBlockTable` | Rich messages | tested |
| `InputRichBlockDetails` | Rich messages | tested |
| `InputRichBlockMap` | Rich messages | tested |
| `InputRichBlockButtons` | Rich messages | tested |
| `InputRichBlockAnimation` | Rich messages | tested |
| `InputRichBlockAudio` | Rich messages | tested |
| `InputRichBlockDocument` | Rich messages | tested |
| `InputRichBlockPhoto` | Rich messages | tested |
| `InputRichBlockVideo` | Rich messages | tested |
| `InputRichBlockVoiceNote` | Rich messages | tested |
| `InputRichBlockThinking` | Rich messages | tested |
| `InlineQuery` | Inline mode | tested |
| `InlineQueryResultsButton` | Inline mode | tested |
| `InlineQueryResult` | Inline mode | tested |
| `InlineQueryResultArticle` | Inline mode | tested |
| `InlineQueryResultPhoto` | Inline mode | tested |
| `InlineQueryResultGif` | Inline mode | tested |
| `InlineQueryResultMpeg4Gif` | Inline mode | tested |
| `InlineQueryResultVideo` | Inline mode | tested |
| `InlineQueryResultAudio` | Inline mode | tested |
| `InlineQueryResultVoice` | Inline mode | tested |
| `InlineQueryResultDocument` | Inline mode | tested |
| `InlineQueryResultLocation` | Inline mode | tested |
| `InlineQueryResultVenue` | Inline mode | tested |
| `InlineQueryResultContact` | Inline mode | tested |
| `InlineQueryResultGame` | Inline mode | tested |
| `InlineQueryResultCachedPhoto` | Inline mode | tested |
| `InlineQueryResultCachedGif` | Inline mode | tested |
| `InlineQueryResultCachedMpeg4Gif` | Inline mode | tested |
| `InlineQueryResultCachedSticker` | Inline mode | tested |
| `InlineQueryResultCachedDocument` | Inline mode | tested |
| `InlineQueryResultCachedVideo` | Inline mode | tested |
| `InlineQueryResultCachedVoice` | Inline mode | tested |
| `InlineQueryResultCachedAudio` | Inline mode | tested |
| `InputMessageContent` | Inline mode | tested |
| `InputTextMessageContent` | Inline mode | tested |
| `InputRichMessageContent` | Inline mode | tested |
| `InputLocationMessageContent` | Inline mode | tested |
| `InputVenueMessageContent` | Inline mode | tested |
| `InputContactMessageContent` | Inline mode | tested |
| `InputInvoiceMessageContent` | Inline mode | tested |
| `InputWidgetMessageContent` | Inline mode | tested |
| `InputSharedWidgetMessageContent` | Inline mode | tested |
| `ChosenInlineResult` | Inline mode | tested |
| `LabeledPrice` | Payments | tested |
| `Invoice` | Payments | tested |
| `ShippingAddress` | Payments | tested |
| `OrderInfo` | Payments | tested |
| `ShippingOption` | Payments | tested |
| `SuccessfulPayment` | Payments | tested |
| `RefundedPayment` | Payments | tested |
| `ShippingQuery` | Payments | tested |
| `PreCheckoutQuery` | Payments | tested |
| `PaidMediaPurchased` | Payments | tested |
| `RevenueWithdrawalState` | Payments | tested |
| `RevenueWithdrawalStatePending` | Payments | tested |
| `RevenueWithdrawalStateSucceeded` | Payments | tested |
| `RevenueWithdrawalStateFailed` | Payments | tested |
| `AffiliateInfo` | Payments | tested |
| `TransactionPartner` | Payments | tested |
| `TransactionPartnerUser` | Payments | tested |
| `TransactionPartnerChat` | Payments | tested |
| `TransactionPartnerAffiliateProgram` | Payments | tested |
| `TransactionPartnerFragment` | Payments | tested |
| `TransactionPartnerTelegramAds` | Payments | tested |
| `TransactionPartnerTelegramApi` | Payments | tested |
| `TransactionPartnerOther` | Payments | tested |
| `StarTransaction` | Payments | tested |
| `StarTransactions` | Payments | tested |
| `PassportData` | Telegram Passport | tested |
| `PassportFile` | Telegram Passport | tested |
| `EncryptedPassportElement` | Telegram Passport | tested |
| `EncryptedCredentials` | Telegram Passport | tested |
| `PassportElementError` | Telegram Passport | tested |
| `PassportElementErrorDataField` | Telegram Passport | tested |
| `PassportElementErrorFrontSide` | Telegram Passport | tested |
| `PassportElementErrorReverseSide` | Telegram Passport | tested |
| `PassportElementErrorSelfie` | Telegram Passport | tested |
| `PassportElementErrorFile` | Telegram Passport | tested |
| `PassportElementErrorFiles` | Telegram Passport | tested |
| `PassportElementErrorTranslationFile` | Telegram Passport | tested |
| `PassportElementErrorTranslationFiles` | Telegram Passport | tested |
| `PassportElementErrorUnspecified` | Telegram Passport | tested |
| `Game` | Games | tested |
| `CallbackGame` | Games | tested |
| `GameHighScore` | Games | tested |

## TL groups (layer 238)

All constructors and functions are generated, so status is tracked per group. `tested` means that each one is encoded and decoded against data from a second encoder.

| Group | Constructors | Functions | Status |
|---|---|---|---|
| `(root)` | 1432 | 15 | tested |
| `account` | 41 | 129 | tested |
| `aicompose` | 2 | 8 | tested |
| `auth` | 29 | 30 | tested |
| `bots` | 6 | 45 | tested |
| `channels` | 8 | 59 | tested |
| `chatlists` | 5 | 11 | tested |
| `communities` | 2 | 9 | tested |
| `contacts` | 13 | 30 | tested |
| `ephemeral` | 2 | 8 | tested |
| `feed` | 8 | 15 | tested |
| `folders` | 0 | 1 | tested |
| `fragment` | 1 | 1 | tested |
| `help` | 32 | 25 | tested |
| `langpack` | 0 | 5 | tested |
| `messages` | 99 | 274 | tested |
| `payments` | 44 | 85 | tested |
| `phone` | 8 | 43 | tested |
| `photos` | 3 | 5 | tested |
| `premium` | 3 | 5 | tested |
| `smsjobs` | 2 | 7 | tested |
| `stats` | 6 | 8 | tested |
| `stickers` | 1 | 11 | tested |
| `storage` | 10 | 0 | tested |
| `stories` | 11 | 33 | tested |
| `test` | 0 | 2 | tested |
| `toncenter` | 2 | 2 | tested |
| `updates` | 8 | 3 | tested |
| `upload` | 5 | 8 | tested |
| `users` | 5 | 7 | tested |
| `wallet` | 15 | 29 | tested |

## aiogram 3.34.0 features

| Feature | aiogram location | Phase | Status |
|---|---|---|---|
| Bot client, default properties, custom API server (local Bot API) | `client/` | 2 | tested |
| HTTP session and request middlewares | `client/session/` | 2 | tested |
| File upload (path, bytes, URL, file_id) and download | `types/input_file, client/bot` | 2 | done |
| Typed errors, including retry-after and chat migration | `exceptions.py` | 2 | tested |
| Enums: `bot_command_scope_type`, `bot_subscription_updated_state`, `button_style`, `chat_action`, `chat_boost_source_type`, `chat_member_status`, `chat_type`, `content_type`, `currency`, `dice_emoji`, `encrypted_passport_element`, `inline_query_result_type`, `input_media_type`, `input_paid_media_type`, `input_profile_photo_type`, `input_rich_block_type`, `input_story_content_type`, `keyboard_button_poll_type_type`, `mask_position_point`, `menu_button_type`, `message_entity_type`, `message_origin_type`, `owned_gift_type`, `paid_media_type`, `parse_mode`, `passport_element_error_type`, `poll_type`, `reaction_type_type`, `revenue_withdrawal_state_type`, `rich_block_type`, `rich_text_type`, `sticker_format`, `sticker_type`, `story_area_type_type`, `topic_icon_color`, `transaction_partner_type`, `transaction_partner_user_transaction_type_enum`, `update_type` | `enums/` | 2 | done |
| Router tree with nested routers | `dispatcher/router.py` | 3 | tested |
| Dispatcher, long polling, several bots in one process | `dispatcher/dispatcher.py` | 3 | tested |
| Allowed-updates resolution from registered handlers | `utils, dispatcher` | 3 | tested |
| Outer and inner middlewares: `base`, `data`, `error`, `manager`, `user_context` | `dispatcher/middlewares/` | 3 | tested |
| Handler data injection and flags | `dispatcher/event, flags.py` | 3 | tested |
| Filters: `base`, `callback_data`, `chat_member_updated`, `command`, `exception`, `logic`, `magic_data`, `state` | `filters/` | 3 | tested |
| Magic filter `F` | `utils/magic_filter.py` | 3 | tested |
| Class-based handlers: `base`, `callback_query`, `chat_member`, `chosen_inline_result`, `error`, `inline_query`, `message`, `poll`, `pre_checkout_query`, `shipping_query` | `handlers/` | 3 | skip |
| Error handlers and exception filters | `filters/exception.py` | 3 | tested |
| FSM context, states, strategies | `fsm/` | 3 | tested |
| Scenes and wizards | `fsm/scene.py` | 3 | tested |
| FSM storage: `base`, `memory`, `mongo`, `pymongo`, `redis` (plus SQLite and PostgreSQL) | `fsm/storage/` | 3 | tested, Redis and PostgreSQL against real servers; MongoDB skipped: Blood has no client for it |
| Event isolation (per-chat locking) | `fsm/storage/` | 3 | tested |
| Webhook server, secret token, IP allow-list | `webhook/` | 3 | tested |
| Utilities: `auth_widget`, `backoff`, `callback_answer`, `chat_action`, `chat_member`, `class_attrs_resolver`, `deep_linking`, `formatting`, `keyboard`, `link`, `magic_filter`, `markdown`, `media_group`, `mixins`, `payload`, `serialization`, `text_decorations`, `token`, `warnings`, `web_app`, `web_app_signature` | `utils/` | 3 | tested |
| i18n | `utils/i18n/` | 3 | tested |
| Test toolkit (mock bot and update feeder): `actors`, `blueprint`, `calls`, `defaults`, `environment`, `errors`, `flood`, `markup`, `modeling`, `mounting`, `overrides`, `plugin`, `rejections`, `rich`, `routing`, `session`, `synthesis`, `waiting`, `world` | `test/` | 3 | wip |

Differences from aiogram, on purpose:

- Class-based handlers are skipped: Blood has no classes, and routes with one `handle` function take their place.
- Middlewares are the `Hooks` service around updates and wrapping layers (`Bot.Defaults`, `Bot.Retry`, `Bot.Throttle`) around requests.
- Routers are lists of routes; `guard` adds a shared filter to a list.
- Several bots in one process each run in their own `provide`, as in `examples/src/many.blood`.
- FSM storage: memory and files are in the core; SQLite, Redis and PostgreSQL are the packages in `storage/`. `Storage.check` tests a storage of your own.
- The test toolkit is `Bot.Mock`, `Dispatcher.feed` and `Actor`, a pretend user whose deeds become updates. aiogram's simulated Telegram world has no counterpart yet.

## Kurigram 2.2.28 features

| Feature | Kurigram location | Phase | Status |
|---|---|---|---|
| TCP transports: abridged, intermediate, padded intermediate, full, obfuscated variants | `connection/transport/tcp` | 4 | tested; the padded one also with Telegram's test server |
| SOCKS4, SOCKS5 and HTTP proxies | `connection/proxy.py` | 4 | tested against scripted proxies |
| MTProxy, including fake-TLS secrets | `crypto/faketls.py` | 5 | wip: the framing is tested offline |
| Auth key creation, RSA_PAD, DH checks | `session/auth.py` | 4 | tested, also with Telegram's test server |
| MTProto 2.0 encryption, salts, acks, containers, gzip | `session/, crypto/` | 4 | tested; an encrypted ping also with Telegram's test server |
| Multi-DC sessions, DC migration, media sessions | `session/` | 5 | tested against scripted answers and a scripted server; one query with Telegram's test server |
| Sign-in: phone code, 2FA (SRP), QR, bot token, sign-up flows | `methods/auth, qrlogin.py` | 5 | tested against scripted answers |
| Session storage: file, memory, exportable string, any FSM storage | `storage/` | 5 | tested |
| Peer cache and access hashes | `storage/, methods/advanced` | 5 | tested |
| Update handling with gap recovery (getDifference) | `client.py, dispatcher.py` | 5 | tested against scripted answers |
| Raw API: invoke any TL function | `methods/advanced/invoke` | 4 | tested against scripted answers |
| Parallel upload and download, streaming, CDN DCs | `methods/messages, client.py` | 6 | wip: tested against scripted answers; content servers (CDN) missing |
| HTML and Markdown parsers and unparsers | `parser/` | 3 | tested |
| Bot API compatible file_id codec | `file_id.py` | 6 | tested against a separate encoder; not yet with an ID from Telegram |
| Decorators and handler groups, stop and continue propagation | `methods/decorators, dispatcher.py` | 5 | tested against scripted answers; routes are data |
| Smart plugins | `client.py` | 5 | skip: Blood cannot load code at run time; parts are lists of routes with a handler each, as in `examples/src/parts.blood` |
| Built-in filters | `filters.py` | 5 | tested |
| FloodWait auto-sleep, typed RPC errors | `errors/` | 4 | tested against scripted answers |
| idle, compose (run several clients) | `methods/utilities` | 5 | written: `serve_client`, `examples.accounts` |
| Handlers: `business_connection_handler`, `business_message_handler`, `callback_query_handler`, `chat_boost_handler`, `chat_join_request_handler`, `chat_member_updated_handler`, `chosen_inline_result_handler`, `connect_handler`, `deleted_business_messages_handler`, `deleted_messages_handler`, `disconnect_handler`, `edited_business_message_handler`, `edited_message_handler`, `error_handler`, `guest_message_handler`, `inline_query_handler`, `managed_bot_updated_handler`, `message_handler`, `message_reaction_count_handler`, `message_reaction_handler`, `poll_handler`, `pre_checkout_query_handler`, `purchased_paid_media_handler`, `raw_update_handler`, `shared_widget_query_handler`, `shipping_query_handler`, `start_handler`, `stop_handler`, `stopped_message_generation_handler`, `story_handler`, `user_status_handler`, `widget_query_handler` | `handlers/` | 5 | wip: a kind or hook for each exists; connect and disconnect are not reported yet |

### Kurigram high-level methods

#### account (10)

| Method | Status |
|---|---|
| `add_profile_audio` | written |
| `get_account_ttl` | written |
| `get_global_privacy_settings` | written |
| `get_privacy` | written |
| `remove_profile_audio` | written |
| `set_account_ttl` | written |
| `set_global_privacy_settings` | written |
| `set_inactive_session_ttl` | written |
| `set_privacy` | written |
| `set_profile_audio_position` | written |

#### advanced (5)

| Method | Status |
|---|---|
| `get_app_config` | written |
| `invoke` | tested |
| `recover_gaps` | written |
| `resolve_peer` | tested |
| `save_file` | tested |

#### auth (19)

| Method | Status |
|---|---|
| `accept_terms_of_service` | written |
| `change_phone_number` | written |
| `check_password` | tested |
| `connect` | tested: `bloodgram.mtproto.start_network`, connections open with the first query |
| `disconnect` | tested: `Network.close` |
| `get_active_sessions` | written |
| `get_password_hint` | written |
| `initialize` | tested: `start_client` |
| `log_out` | written |
| `recover_password` | written |
| `resend_phone_number_code` | written |
| `reset_session` | written |
| `reset_sessions` | written |
| `send_phone_number_code` | tested |
| `send_recovery_code` | written |
| `sign_in` | tested |
| `sign_in_bot` | written |
| `sign_up` | written |
| `terminate` | tested: `stop_client` |

#### bots (49)

| Method | Status |
|---|---|
| `answer_callback_query` | written |
| `answer_chat_join_request_query` | written |
| `answer_guest_query` | written |
| `answer_inline_query` | written |
| `answer_pre_checkout_query` | tested |
| `answer_shipping_query` | written |
| `answer_web_app_query` | written |
| `answer_widget_query` | written |
| `check_bot_username` | written |
| `create_bot` | written |
| `create_invoice_link` | written |
| `delete_bot_commands` | written |
| `delete_ephemeral_message` | written |
| `edit_bot_profile_widget_chat_data` | written |
| `edit_bot_profile_widget_data` | written |
| `edit_ephemeral_message_caption` | written |
| `edit_ephemeral_message_media` | written |
| `edit_ephemeral_message_reply_markup` | written |
| `edit_ephemeral_message_text` | written |
| `edit_user_star_subscription` | written |
| `get_bot_commands` | written |
| `get_bot_default_privileges` | written |
| `get_bot_info_description` | written |
| `get_bot_info_short_description` | written |
| `get_bot_name` | written |
| `get_bot_profile_widget_public_data` | written |
| `get_bot_profile_widget_query_answer` | written |
| `get_chat_menu_button` | written |
| `get_game_high_scores` | written |
| `get_inline_bot_results` | written |
| `get_managed_bot_access_settings` | written |
| `get_managed_bot_token` | tested |
| `get_owned_bots` | written |
| `refund_star_payment` | written |
| `replace_managed_bot_token` | tested |
| `request_callback_answer` | written |
| `send_chat_join_request_web_app` | written |
| `send_game` | written |
| `send_inline_bot_result` | written |
| `send_invoice` | written |
| `set_bot_commands` | written |
| `set_bot_default_privileges` | written |
| `set_bot_info_description` | written |
| `set_bot_info_short_description` | written |
| `set_bot_name` | written |
| `set_chat_menu_button` | written |
| `set_game_score` | written |
| `set_managed_bot_access_settings` | written |
| `set_my_settings` | written |

#### business (5)

| Method | Status |
|---|---|
| `delete_business_messages` | tested |
| `get_business_account_gifts` | written |
| `get_business_account_star_balance` | written |
| `get_business_connection` | written |
| `transfer_business_account_stars` | written |

#### chats (87)

| Method | Status |
|---|---|
| `add_chat_members` | written |
| `archive_chats` | written |
| `ban_chat_member` | tested |
| `close_forum_topic` | written |
| `create_channel` | written |
| `create_folder` | tested |
| `create_folder_invite_link` | written |
| `create_forum_topic` | written |
| `create_group` | written |
| `create_supergroup` | written |
| `delete_all_message_reactions` | written |
| `delete_channel` | written |
| `delete_chat_photo` | written |
| `delete_folder` | written |
| `delete_folder_invite_link` | tested |
| `delete_forum_topic` | tested |
| `delete_message_reaction` | written |
| `delete_supergroup` | written |
| `delete_user_history` | written |
| `edit_folder` | written |
| `edit_folder_invite_link` | written |
| `edit_forum_topic` | written |
| `get_chat` | written |
| `get_chat_event_log` | written |
| `get_chat_member` | tested |
| `get_chat_members` | written |
| `get_chat_members_count` | written |
| `get_chat_online_count` | written |
| `get_chat_settings` | written |
| `get_chat_share_theme_backdrops` | written |
| `get_chats_for_folder_invite_link` | tested |
| `get_dialogs` | written |
| `get_dialogs_count` | written |
| `get_direct_messages_topics` | written |
| `get_direct_messages_topics_by_id` | written |
| `get_folder_invite_links` | written |
| `get_folders` | written |
| `get_forum_topics` | written |
| `get_forum_topics_by_id` | written |
| `get_personal_channels` | written |
| `get_send_as_chats` | written |
| `get_similar_channels` | written |
| `get_suitable_discussion_chats` | written |
| `get_top_chats` | written |
| `hide_general_forum_topic` | written |
| `join_chat` | tested |
| `join_folder` | written |
| `leave_chat` | written |
| `leave_folder` | written |
| `mark_chat_unread` | written |
| `pin_chat_message` | written |
| `pin_forum_topic` | written |
| `process_chat_has_protected_content_disable_request` | written |
| `promote_chat_member` | written |
| `reopen_forum_topic` | written |
| `reorder_active_usernames` | tested |
| `reorder_folders` | written |
| `restrict_chat_member` | written |
| `set_administrator_title` | written |
| `set_chat_accent_color` | written |
| `set_chat_description` | written |
| `set_chat_direct_messages_group` | written |
| `set_chat_discussion_group` | written |
| `set_chat_member_tag` | written |
| `set_chat_permissions` | written |
| `set_chat_photo` | written |
| `set_chat_profile_accent_color` | written |
| `set_chat_protected_content` | written |
| `set_chat_title` | tested |
| `set_chat_ttl` | written |
| `set_chat_username` | written |
| `set_main_profile_tab` | written |
| `set_send_as_chat` | written |
| `set_slow_mode` | written |
| `set_upgraded_gift_colors` | written |
| `toggle_folder_tags` | written |
| `toggle_forum_topics` | written |
| `toggle_join_to_send` | written |
| `transfer_chat_ownership` | written |
| `unarchive_chats` | written |
| `unban_chat_member` | written |
| `unhide_general_forum_topic` | written |
| `unpin_all_chat_messages` | written |
| `unpin_all_forum_topic_messages` | written |
| `unpin_chat_message` | written |
| `unpin_forum_topic` | written |
| `update_chat_notifications` | written |

#### contacts (8)

| Method | Status |
|---|---|
| `add_contact` | written |
| `delete_contacts` | written |
| `get_blocked_message_senders` | written |
| `get_contacts` | tested |
| `get_contacts_count` | written |
| `import_contacts` | written |
| `search_contacts` | written |
| `set_contact_note` | written |

#### decorators (34)

| Method | Status |
|---|---|
| `handler_type` | skip: a helper for Python decorators; routes are data here |
| `on_business_connection` | written: `ClientRoute.on(.BusinessConnection, ..)` |
| `on_business_message` | written: `ClientRoute.on(.BusinessMessage, ..)` |
| `on_callback_query` | written: `ClientRoute.on(.CallbackQuery, ..)` |
| `on_chat_boost` | written: `ClientRoute.on(.ChatBoost, ..)` |
| `on_chat_join_request` | written: `ClientRoute.on(.ChatJoinRequest, ..)` |
| `on_chat_member_updated` | written: `ClientRoute.on(.ChatMember, ..)` |
| `on_chosen_inline_result` | written: `ClientRoute.on(.ChosenInlineResult, ..)` |
| `on_connect` | tested: `ClientHooks.connected` |
| `on_deleted_business_messages` | written: `ClientRoute.on(.DeletedBusinessMessages, ..)` |
| `on_deleted_messages` | written: `ClientRoute.on(.DeletedMessages, ..)` |
| `on_disconnect` | tested: the connections report it; `ClientHooks.disconnected` passes it on |
| `on_edited_business_message` | written: `ClientRoute.on(.EditedBusinessMessage, ..)` |
| `on_edited_message` | written: `ClientRoute.on(.EditedMessage, ..)` |
| `on_error` | written: `ClientHooks.failed` |
| `on_guest_message` | written: `ClientRoute.on(.GuestMessage, ..)` |
| `on_inline_query` | written: `ClientRoute.on(.InlineQuery, ..)` |
| `on_managed_bot` | written: `ClientRoute.on(.ManagedBot, ..)` |
| `on_message` | written: `ClientRoute.on(.Message, ..)` |
| `on_message_reaction` | written: `ClientRoute.on(.MessageReaction, ..)` |
| `on_message_reaction_count` | written: `ClientRoute.on(.MessageReactionCount, ..)` |
| `on_poll` | written: `ClientRoute.on(.Poll, ..)` |
| `on_pre_checkout_query` | written: `ClientRoute.on(.PreCheckoutQuery, ..)` |
| `on_purchased_paid_media` | written: `ClientRoute.on(.PurchasedPaidMedia, ..)` |
| `on_raw_update` | written: `ClientRoute.any` |
| `on_shared_widget_query` | written: `ClientRoute.on(.SharedWidgetQuery, ..)` |
| `on_shipping_query` | written: `ClientRoute.on(.ShippingQuery, ..)` |
| `on_start` | tested: `ClientHooks.started` |
| `on_stop` | tested: `ClientHooks.stopping` |
| `on_stopped_message_generation` | written: `ClientRoute.on(.StoppedMessageGeneration, ..)` |
| `on_story` | written: `ClientRoute.on(.Story, ..)` |
| `on_user_status` | written: `ClientRoute.on(.UserStatus, ..)` |
| `on_widget_query` | written: `ClientRoute.on(.WidgetQuery, ..)` |
| `unbound_arguments` | skip: a helper for Python decorators; routes are data here |

#### folders (1)

| Method | Status |
|---|---|
| `check_chat_folder_invite_link` | written |

#### invite_links (17)

| Method | Status |
|---|---|
| `approve_all_chat_join_requests` | written |
| `approve_chat_join_request` | written |
| `create_chat_invite_link` | written |
| `decline_all_chat_join_requests` | written |
| `decline_chat_join_request` | written |
| `delete_chat_admin_invite_links` | written |
| `delete_chat_invite_link` | written |
| `edit_chat_invite_link` | written |
| `export_chat_invite_link` | written |
| `get_chat_admin_invite_links` | written |
| `get_chat_admin_invite_links_count` | written |
| `get_chat_admins_with_invite_links` | written |
| `get_chat_invite_link` | written |
| `get_chat_invite_link_joiners` | written |
| `get_chat_invite_link_joiners_count` | written |
| `get_chat_join_requests` | written |
| `revoke_chat_invite_link` | written |

#### messages (91)

| Method | Status |
|---|---|
| `add_checklist_tasks` | written |
| `add_poll_option` | written |
| `add_to_gifs` | written |
| `approve_suggested_post` | written |
| `compose_text_with_ai` | written |
| `copy_media_group` | written |
| `copy_message` | written |
| `decline_suggested_post` | written |
| `delete_chat_history` | written |
| `delete_direct_messages_chat_topic_history` | tested |
| `delete_messages` | written |
| `delete_poll_option` | tested |
| `download_media` | tested |
| `edit_inline_caption` | written |
| `edit_inline_media` | written |
| `edit_inline_reply_markup` | tested |
| `edit_inline_text` | written |
| `edit_message_caption` | written |
| `edit_message_checklist` | written |
| `edit_message_media` | written |
| `edit_message_reply_markup` | written |
| `edit_message_text` | written |
| `edit_message_widget_data` | written |
| `edit_shared_widget_data` | written |
| `fix_text_with_ai` | written |
| `forward_media_group` | written |
| `forward_messages` | written |
| `get_available_effects` | written |
| `get_chat_history` | tested |
| `get_chat_history_count` | written |
| `get_direct_messages_chat_topic_history` | written |
| `get_discussion_message` | written |
| `get_discussion_replies` | written |
| `get_discussion_replies_count` | written |
| `get_main_web_app` | written |
| `get_media_group` | tested |
| `get_messages` | written |
| `get_scheduled_messages` | written |
| `get_user_personal_chat_messages` | written |
| `get_web_app_link_url` | written |
| `get_web_app_url` | written |
| `mark_checklist_tasks_as_done` | written |
| `open_web_app` | written |
| `read_chat_history` | written |
| `read_mentions` | written |
| `read_reactions` | written |
| `retract_vote` | written |
| `search_global` | written |
| `search_global_count` | written |
| `search_messages` | written |
| `search_messages_count` | written |
| `search_posts` | written |
| `search_posts_count` | written |
| `send_animation` | written |
| `send_audio` | written |
| `send_cached_media` | written |
| `send_chat_action` | written |
| `send_checklist` | written |
| `send_contact` | written |
| `send_dice` | written |
| `send_document` | written |
| `send_live_photo` | written |
| `send_location` | written |
| `send_media_group` | written |
| `send_message` | tested |
| `send_message_draft` | written |
| `send_paid_media` | written |
| `send_paid_reaction` | written |
| `send_photo` | written |
| `send_poll` | written |
| `send_reaction` | written |
| `send_rich_message` | written |
| `send_rich_message_draft` | written |
| `send_screenshot_notification` | written |
| `send_shared_widget` | written |
| `send_sticker` | written |
| `send_venue` | written |
| `send_video` | written |
| `send_video_note` | written |
| `send_voice` | written |
| `send_web_page` | written |
| `send_widget` | written |
| `set_direct_messages_chat_topic_is_marked_as_unread` | written |
| `start_bot` | written |
| `stop_poll` | written |
| `stream_media` | tested |
| `summarize_message` | written |
| `translate_message_text` | written |
| `translate_text` | written |
| `view_messages` | written |
| `vote_poll` | tested |

#### newsfeed (11)

| Method | Status |
|---|---|
| `click_newsfeed_sponsored_message` | written |
| `get_newsfeed` | written |
| `get_newsfeed_interest_categories` | written |
| `get_newsfeed_sponsored_messages` | written |
| `get_recommended_newsfeed` | written |
| `read_newsfeed` | written |
| `report_newsfeed_sponsored_message` | written |
| `search_recommended_newsfeed` | written |
| `set_newsfeed_interest_categories` | written |
| `set_newsfeed_message_interest` | written |
| `view_newsfeed_sponsored_message` | written |

#### password (3)

| Method | Status |
|---|---|
| `change_cloud_password` | written |
| `enable_cloud_password` | written |
| `remove_cloud_password` | written |

#### payments (45)

| Method | Status |
|---|---|
| `add_collection_gifts` | written |
| `apply_gift_code` | written |
| `buy_gift_upgrade` | written |
| `check_gift_code` | written |
| `convert_gift_to_stars` | written |
| `craft_gift` | written |
| `create_gift_collection` | written |
| `delete_gift` | written |
| `delete_gift_collection` | written |
| `drop_gift_original_details` | written |
| `edit_star_subscription` | written |
| `get_available_gifts` | written |
| `get_chat_gifts` | written |
| `get_chat_gifts_count` | written |
| `get_gift_auction_state` | written |
| `get_gift_collections` | written |
| `get_gift_upgrade_preview` | written |
| `get_gift_upgrade_variants` | written |
| `get_gifts_for_crafting` | written |
| `get_payment_form` | written |
| `get_stars_balance` | written |
| `get_ton_balance` | written |
| `get_upgraded_gift` | written |
| `get_upgraded_gift_value_info` | written |
| `gift_premium_with_stars` | written |
| `hide_gift` | written |
| `increase_gift_auction_bid` | written |
| `place_gift_auction_bid` | written |
| `process_gift_purchase_offer` | tested |
| `remove_collection_gifts` | written |
| `reorder_collection_gifts` | written |
| `reorder_gift_collections` | written |
| `reuse_star_subscription` | written |
| `search_gifts_for_resale` | written |
| `send_gift` | written |
| `send_gift_purchase_offer` | written |
| `send_payment_form` | written |
| `send_resold_gift` | written |
| `set_gift_collection_name` | written |
| `set_gift_resale_price` | written |
| `set_pinned_gifts` | written |
| `show_gift` | written |
| `suggest_birthday` | written |
| `transfer_gift` | written |
| `upgrade_gift` | written |

#### phone (1)

| Method | Status |
|---|---|
| `get_call_members` | written |

#### premium (3)

| Method | Status |
|---|---|
| `apply_boost` | written |
| `get_boosts` | written |
| `get_boosts_status` | written |

#### stickers (28)

| Method | Status |
|---|---|
| `add_favorite_sticker` | written |
| `add_recent_sticker` | written |
| `add_sticker_to_set` | written |
| `change_sticker_set` | written |
| `clear_recent_stickers` | written |
| `create_new_sticker_set` | written |
| `delete_sticker_from_set` | written |
| `delete_sticker_set` | written |
| `get_custom_emoji_stickers` | written |
| `get_favorite_stickers` | written |
| `get_owned_sticker_sets` | written |
| `get_recent_stickers` | written |
| `get_sticker_set` | written |
| `get_suggested_sticker_set_name` | written |
| `remove_favorite_sticker` | written |
| `remove_recent_sticker` | written |
| `reorder_installed_sticker_sets` | written |
| `replace_sticker_in_set` | written |
| `search_sticker_sets` | written |
| `search_stickers` | written |
| `set_custom_emoji_sticker_set_thumbnail` | written |
| `set_sticker_emoji_list` | written |
| `set_sticker_keywords` | written |
| `set_sticker_mask_position` | written |
| `set_sticker_position_in_set` | written |
| `set_sticker_set_thumbnail` | written |
| `set_sticker_set_title` | written |
| `upload_sticker_file` | written |

#### stories (21)

| Method | Status |
|---|---|
| `can_post_stories` | written |
| `copy_story` | written |
| `delete_stories` | written |
| `edit_story_caption` | written |
| `edit_story_media` | written |
| `edit_story_privacy` | written |
| `enable_stealth_mode` | written |
| `forward_story` | written |
| `get_all_stories` | written |
| `get_archived_stories` | written |
| `get_chat_stories` | written |
| `get_pinned_stories` | written |
| `get_stories` | written |
| `get_story_views` | written |
| `hide_chat_stories` | written |
| `pin_chat_stories` | written |
| `read_chat_stories` | written |
| `send_story` | written |
| `show_chat_stories` | written |
| `unpin_chat_stories` | written |
| `view_stories` | written |

#### users (19)

| Method | Status |
|---|---|
| `block_user` | written |
| `check_username` | written |
| `delete_profile_photos` | written |
| `get_chat_audios` | written |
| `get_chat_audios_count` | written |
| `get_chat_photos` | written |
| `get_chat_photos_count` | written |
| `get_common_chats` | written |
| `get_default_emoji_statuses` | written |
| `get_me` | written |
| `get_users` | written |
| `set_emoji_status` | written |
| `set_personal_channel` | written |
| `set_profile_photo` | written |
| `set_username` | written |
| `unblock_user` | written |
| `update_birthday` | written |
| `update_profile` | written |
| `update_status` | written |

#### utilities (10)

| Method | Status |
|---|---|
| `add_handler` | skip: routes are fixed when the program is built |
| `compose` | written: `examples.accounts` runs several accounts in one process |
| `export_session_string` | tested |
| `idle` | written: `serve_client` runs until `ClientSwitch.stop`; `serve_client_with_signals` also until Ctrl+C |
| `remove_handler` | skip: routes are fixed when the program is built |
| `restart` | tested: `ClientSwitch.restart` |
| `run` | tested: `serve_client`, over a scripted network |
| `start` | tested: `start_client` |
| `stop` | tested: `ClientSwitch.stop` |
| `stop_transmission` | tested: `Progress.stopped` |

#### wallet (9)

| Method | Status |
|---|---|
| `create_user_wallet` | written |
| `delete_ton_wallet` | written |
| `get_address_ton_wallet` | written |
| `get_ton_wallet_ownership_proof_challenge` | written |
| `get_ton_wallet_stake_transaction` | written |
| `get_ton_wallet_staking_info` | written |
| `get_ton_wallet_unstake_transaction` | written |
| `get_user_ton_wallet_addresses` | written |
| `replace_ton_wallet` | written |
