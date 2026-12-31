# BloodGram parity

Status values: `todo`, `wip`, `done`, `tested` (done and covered by tests), `skip` (with a reason).
Everything is `todo` until the owner approves the build. Phase numbers refer to [plan.md](plan.md).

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
| `getUpdates` | Getting updates | todo |
| `setWebhook` | Getting updates | todo |
| `deleteWebhook` | Getting updates | todo |
| `getWebhookInfo` | Getting updates | todo |
| `getMe` | Available methods | todo |
| `logOut` | Available methods | todo |
| `close` | Available methods | todo |
| `sendMessage` | Available methods | todo |
| `forwardMessage` | Available methods | todo |
| `forwardMessages` | Available methods | todo |
| `copyMessage` | Available methods | todo |
| `copyMessages` | Available methods | todo |
| `sendPhoto` | Available methods | todo |
| `sendLivePhoto` | Available methods | todo |
| `sendAudio` | Available methods | todo |
| `sendDocument` | Available methods | todo |
| `sendVideo` | Available methods | todo |
| `sendAnimation` | Available methods | todo |
| `sendVoice` | Available methods | todo |
| `sendVideoNote` | Available methods | todo |
| `sendWidget` | Available methods | todo |
| `sendSharedWidget` | Available methods | todo |
| `sendPaidMedia` | Available methods | todo |
| `sendMediaGroup` | Available methods | todo |
| `sendLocation` | Available methods | todo |
| `sendVenue` | Available methods | todo |
| `sendContact` | Available methods | todo |
| `sendPoll` | Available methods | todo |
| `sendChecklist` | Available methods | todo |
| `sendDice` | Available methods | todo |
| `sendMessageDraft` | Available methods | todo |
| `sendChatAction` | Available methods | todo |
| `setMessageReaction` | Available methods | todo |
| `getUserProfilePhotos` | Available methods | todo |
| `getUserProfileAudios` | Available methods | todo |
| `setUserEmojiStatus` | Available methods | todo |
| `getFile` | Available methods | todo |
| `banChatMember` | Available methods | todo |
| `unbanChatMember` | Available methods | todo |
| `restrictChatMember` | Available methods | todo |
| `promoteChatMember` | Available methods | todo |
| `setChatAdministratorCustomTitle` | Available methods | todo |
| `setChatMemberTag` | Available methods | todo |
| `banChatSenderChat` | Available methods | todo |
| `unbanChatSenderChat` | Available methods | todo |
| `setChatPermissions` | Available methods | todo |
| `exportChatInviteLink` | Available methods | todo |
| `createChatInviteLink` | Available methods | todo |
| `editChatInviteLink` | Available methods | todo |
| `createChatSubscriptionInviteLink` | Available methods | todo |
| `editChatSubscriptionInviteLink` | Available methods | todo |
| `revokeChatInviteLink` | Available methods | todo |
| `approveChatJoinRequest` | Available methods | todo |
| `declineChatJoinRequest` | Available methods | todo |
| `answerChatJoinRequestQuery` | Available methods | todo |
| `sendChatJoinRequestWebApp` | Available methods | todo |
| `setChatPhoto` | Available methods | todo |
| `deleteChatPhoto` | Available methods | todo |
| `setChatTitle` | Available methods | todo |
| `setChatDescription` | Available methods | todo |
| `pinChatMessage` | Available methods | todo |
| `unpinChatMessage` | Available methods | todo |
| `unpinAllChatMessages` | Available methods | todo |
| `leaveChat` | Available methods | todo |
| `getChat` | Available methods | todo |
| `getChatAdministrators` | Available methods | todo |
| `getChatMemberCount` | Available methods | todo |
| `getChatMember` | Available methods | todo |
| `getChatShareThemeBackdrops` | Available methods | todo |
| `getUserPersonalChatMessages` | Available methods | todo |
| `setChatStickerSet` | Available methods | todo |
| `deleteChatStickerSet` | Available methods | todo |
| `getForumTopicIconStickers` | Available methods | todo |
| `createForumTopic` | Available methods | todo |
| `editForumTopic` | Available methods | todo |
| `closeForumTopic` | Available methods | todo |
| `reopenForumTopic` | Available methods | todo |
| `deleteForumTopic` | Available methods | todo |
| `unpinAllForumTopicMessages` | Available methods | todo |
| `editGeneralForumTopic` | Available methods | todo |
| `closeGeneralForumTopic` | Available methods | todo |
| `reopenGeneralForumTopic` | Available methods | todo |
| `hideGeneralForumTopic` | Available methods | todo |
| `unhideGeneralForumTopic` | Available methods | todo |
| `unpinAllGeneralForumTopicMessages` | Available methods | todo |
| `answerCallbackQuery` | Available methods | todo |
| `answerWidgetQuery` | Available methods | todo |
| `answerGuestQuery` | Available methods | todo |
| `getUserChatBoosts` | Available methods | todo |
| `getBusinessConnection` | Available methods | todo |
| `getManagedBotToken` | Available methods | todo |
| `replaceManagedBotToken` | Available methods | todo |
| `getManagedBotAccessSettings` | Available methods | todo |
| `setManagedBotAccessSettings` | Available methods | todo |
| `setMySettings` | Available methods | todo |
| `setMyCommands` | Available methods | todo |
| `deleteMyCommands` | Available methods | todo |
| `getMyCommands` | Available methods | todo |
| `setMyName` | Available methods | todo |
| `getMyName` | Available methods | todo |
| `setMyDescription` | Available methods | todo |
| `getMyDescription` | Available methods | todo |
| `setMyShortDescription` | Available methods | todo |
| `getMyShortDescription` | Available methods | todo |
| `setMyProfilePhoto` | Available methods | todo |
| `removeMyProfilePhoto` | Available methods | todo |
| `setChatMenuButton` | Available methods | todo |
| `getChatMenuButton` | Available methods | todo |
| `setMyDefaultAdministratorRights` | Available methods | todo |
| `getMyDefaultAdministratorRights` | Available methods | todo |
| `getAvailableGifts` | Available methods | todo |
| `sendGift` | Available methods | todo |
| `giftPremiumSubscription` | Available methods | todo |
| `verifyUser` | Available methods | todo |
| `verifyChat` | Available methods | todo |
| `removeUserVerification` | Available methods | todo |
| `removeChatVerification` | Available methods | todo |
| `readBusinessMessage` | Available methods | todo |
| `deleteBusinessMessages` | Available methods | todo |
| `setBusinessAccountName` | Available methods | todo |
| `setBusinessAccountUsername` | Available methods | todo |
| `setBusinessAccountBio` | Available methods | todo |
| `setBusinessAccountProfilePhoto` | Available methods | todo |
| `removeBusinessAccountProfilePhoto` | Available methods | todo |
| `setBusinessAccountGiftSettings` | Available methods | todo |
| `getBusinessAccountStarBalance` | Available methods | todo |
| `transferBusinessAccountStars` | Available methods | todo |
| `getBusinessAccountGifts` | Available methods | todo |
| `getUserGifts` | Available methods | todo |
| `getChatGifts` | Available methods | todo |
| `getUniqueGift` | Available methods | todo |
| `convertGiftToStars` | Available methods | todo |
| `upgradeGift` | Available methods | todo |
| `transferGift` | Available methods | todo |
| `deleteBusinessAccountGift` | Available methods | todo |
| `postStory` | Available methods | todo |
| `repostStory` | Available methods | todo |
| `editStory` | Available methods | todo |
| `deleteStory` | Available methods | todo |
| `answerWebAppQuery` | Available methods | todo |
| `savePreparedInlineMessage` | Available methods | todo |
| `savePreparedKeyboardButton` | Available methods | todo |
| `editMessageText` | Updating messages | todo |
| `editMessageCaption` | Updating messages | todo |
| `editMessageMedia` | Updating messages | todo |
| `editMessageLiveLocation` | Updating messages | todo |
| `stopMessageLiveLocation` | Updating messages | todo |
| `editMessageChecklist` | Updating messages | todo |
| `editMessageWidgetData` | Updating messages | todo |
| `editSharedWidgetData` | Updating messages | todo |
| `editMessageReplyMarkup` | Updating messages | todo |
| `stopPoll` | Updating messages | todo |
| `editEphemeralMessageText` | Updating messages | todo |
| `editEphemeralMessageMedia` | Updating messages | todo |
| `editEphemeralMessageCaption` | Updating messages | todo |
| `editEphemeralMessageReplyMarkup` | Updating messages | todo |
| `approveSuggestedPost` | Updating messages | todo |
| `declineSuggestedPost` | Updating messages | todo |
| `deleteMessage` | Updating messages | todo |
| `deleteMessages` | Updating messages | todo |
| `deleteEphemeralMessage` | Updating messages | todo |
| `deleteMessageReaction` | Updating messages | todo |
| `deleteAllMessageReactions` | Updating messages | todo |
| `sendSticker` | Stickers | todo |
| `getStickerSet` | Stickers | todo |
| `getCustomEmojiStickers` | Stickers | todo |
| `uploadStickerFile` | Stickers | todo |
| `createNewStickerSet` | Stickers | todo |
| `addStickerToSet` | Stickers | todo |
| `setStickerPositionInSet` | Stickers | todo |
| `deleteStickerFromSet` | Stickers | todo |
| `replaceStickerInSet` | Stickers | todo |
| `setStickerEmojiList` | Stickers | todo |
| `setStickerKeywords` | Stickers | todo |
| `setStickerMaskPosition` | Stickers | todo |
| `setStickerSetTitle` | Stickers | todo |
| `setStickerSetThumbnail` | Stickers | todo |
| `setCustomEmojiStickerSetThumbnail` | Stickers | todo |
| `deleteStickerSet` | Stickers | todo |
| `sendRichMessage` | Rich messages | todo |
| `sendRichMessageDraft` | Rich messages | todo |
| `answerInlineQuery` | Inline mode | todo |
| `sendInvoice` | Payments | todo |
| `createInvoiceLink` | Payments | todo |
| `answerShippingQuery` | Payments | todo |
| `answerPreCheckoutQuery` | Payments | todo |
| `getMyStarBalance` | Payments | todo |
| `getStarTransactions` | Payments | todo |
| `refundStarPayment` | Payments | todo |
| `editUserStarSubscription` | Payments | todo |
| `setPassportDataErrors` | Telegram Passport | todo |
| `sendGame` | Games | todo |
| `setGameScore` | Games | todo |
| `getGameHighScores` | Games | todo |

## Bot API types

| Type | Section | Status |
|---|---|---|
| `Update` | Getting updates | todo |
| `WebhookInfo` | Getting updates | todo |
| `BotFullInfo` | Available types | todo |
| `User` | Available types | todo |
| `Chat` | Available types | todo |
| `ChatFullInfo` | Available types | todo |
| `Message` | Available types | todo |
| `MessageId` | Available types | todo |
| `InaccessibleMessage` | Available types | todo |
| `MaybeInaccessibleMessage` | Available types | todo |
| `MessageEntity` | Available types | todo |
| `TextQuote` | Available types | todo |
| `ExternalReplyInfo` | Available types | todo |
| `ReplyParameters` | Available types | todo |
| `EphemeralMessageParameters` | Available types | todo |
| `MessageOrigin` | Available types | todo |
| `MessageOriginUser` | Available types | todo |
| `MessageOriginHiddenUser` | Available types | todo |
| `MessageOriginChat` | Available types | todo |
| `MessageOriginChannel` | Available types | todo |
| `PhotoSize` | Available types | todo |
| `Animation` | Available types | todo |
| `Audio` | Available types | todo |
| `Document` | Available types | todo |
| `LivePhoto` | Available types | todo |
| `Story` | Available types | todo |
| `VideoQuality` | Available types | todo |
| `Video` | Available types | todo |
| `VideoNote` | Available types | todo |
| `Voice` | Available types | todo |
| `Widget` | Available types | todo |
| `PaidMediaInfo` | Available types | todo |
| `PaidMedia` | Available types | todo |
| `PaidMediaLivePhoto` | Available types | todo |
| `PaidMediaPhoto` | Available types | todo |
| `PaidMediaPreview` | Available types | todo |
| `PaidMediaVideo` | Available types | todo |
| `Contact` | Available types | todo |
| `Dice` | Available types | todo |
| `Link` | Available types | todo |
| `PollMedia` | Available types | todo |
| `InputPollMedia` | Available types | todo |
| `InputPollOptionMedia` | Available types | todo |
| `PollOption` | Available types | todo |
| `InputPollOption` | Available types | todo |
| `PollAnswer` | Available types | todo |
| `Poll` | Available types | todo |
| `ChecklistTask` | Available types | todo |
| `Checklist` | Available types | todo |
| `InputChecklistTask` | Available types | todo |
| `InputChecklist` | Available types | todo |
| `Location` | Available types | todo |
| `Venue` | Available types | todo |
| `WebAppData` | Available types | todo |
| `ProximityAlertTriggered` | Available types | todo |
| `MessageAutoDeleteTimerChanged` | Available types | todo |
| `ManagedBotCreated` | Available types | todo |
| `ManagedBotUpdated` | Available types | todo |
| `BotSubscriptionUpdated` | Available types | todo |
| `MessageGenerationStopped` | Available types | todo |
| `PollOptionAdded` | Available types | todo |
| `PollOptionDeleted` | Available types | todo |
| `ChatBoostAdded` | Available types | todo |
| `BackgroundFill` | Available types | todo |
| `BackgroundFillSolid` | Available types | todo |
| `BackgroundFillGradient` | Available types | todo |
| `BackgroundFillFreeformGradient` | Available types | todo |
| `BackgroundType` | Available types | todo |
| `BackgroundTypeFill` | Available types | todo |
| `BackgroundTypeWallpaper` | Available types | todo |
| `BackgroundTypePattern` | Available types | todo |
| `BackgroundTypeChatTheme` | Available types | todo |
| `ChatBackground` | Available types | todo |
| `ChecklistTasksDone` | Available types | todo |
| `ChecklistTasksAdded` | Available types | todo |
| `CommunityChatAdded` | Available types | todo |
| `CommunityChatJoined` | Available types | todo |
| `CommunityChatRemoved` | Available types | todo |
| `ForumTopicCreated` | Available types | todo |
| `ForumTopicClosed` | Available types | todo |
| `ForumTopicEdited` | Available types | todo |
| `ForumTopicReopened` | Available types | todo |
| `GeneralForumTopicHidden` | Available types | todo |
| `GeneralForumTopicUnhidden` | Available types | todo |
| `SharedUser` | Available types | todo |
| `UsersShared` | Available types | todo |
| `ChatShared` | Available types | todo |
| `WriteAccessAllowed` | Available types | todo |
| `VideoChatScheduled` | Available types | todo |
| `VideoChatStarted` | Available types | todo |
| `VideoChatEnded` | Available types | todo |
| `VideoChatParticipantsInvited` | Available types | todo |
| `PaidMessagePriceChanged` | Available types | todo |
| `DirectMessagePriceChanged` | Available types | todo |
| `SuggestedPostApproved` | Available types | todo |
| `SuggestedPostApprovalFailed` | Available types | todo |
| `SuggestedPostDeclined` | Available types | todo |
| `SuggestedPostPaid` | Available types | todo |
| `SuggestedPostRefunded` | Available types | todo |
| `PaidMessagesWaived` | Available types | todo |
| `TonWalletTransfer` | Available types | todo |
| `GiveawayCreated` | Available types | todo |
| `Giveaway` | Available types | todo |
| `GiveawayWinners` | Available types | todo |
| `GiveawayCompleted` | Available types | todo |
| `LinkPreviewOptions` | Available types | todo |
| `SuggestedPostPrice` | Available types | todo |
| `SuggestedPostInfo` | Available types | todo |
| `SuggestedPostParameters` | Available types | todo |
| `DirectMessagesTopic` | Available types | todo |
| `UserProfilePhotos` | Available types | todo |
| `UserProfileAudios` | Available types | todo |
| `File` | Available types | todo |
| `WebAppInfo` | Available types | todo |
| `ReplyKeyboardMarkup` | Available types | todo |
| `KeyboardButton` | Available types | todo |
| `KeyboardButtonRequestUsers` | Available types | todo |
| `KeyboardButtonRequestChat` | Available types | todo |
| `KeyboardButtonRequestManagedBot` | Available types | todo |
| `KeyboardButtonPollType` | Available types | todo |
| `ReplyKeyboardRemove` | Available types | todo |
| `InlineKeyboardMarkup` | Available types | todo |
| `InlineKeyboardButton` | Available types | todo |
| `LoginUrl` | Available types | todo |
| `SwitchInlineQueryChosenChat` | Available types | todo |
| `CopyTextButton` | Available types | todo |
| `DisabledButton` | Available types | todo |
| `CallbackQuery` | Available types | todo |
| `WidgetQueryType` | Available types | todo |
| `WidgetQueryTypeData` | Available types | todo |
| `WidgetQueryTypeSignData` | Available types | todo |
| `WidgetQueryTypeSentTransaction` | Available types | todo |
| `WidgetQueryWallet` | Available types | todo |
| `WidgetQuery` | Available types | todo |
| `SharedWidgetQuery` | Available types | todo |
| `ForceReply` | Available types | todo |
| `Community` | Available types | todo |
| `ChatPhoto` | Available types | todo |
| `ChatInviteLink` | Available types | todo |
| `ChatAdministratorRights` | Available types | todo |
| `ChatMemberUpdated` | Available types | todo |
| `ChatMember` | Available types | todo |
| `ChatMemberOwner` | Available types | todo |
| `ChatMemberAdministrator` | Available types | todo |
| `ChatMemberMember` | Available types | todo |
| `ChatMemberRestricted` | Available types | todo |
| `ChatMemberLeft` | Available types | todo |
| `ChatMemberBanned` | Available types | todo |
| `ChatJoinRequest` | Available types | todo |
| `ChatPermissions` | Available types | todo |
| `Birthdate` | Available types | todo |
| `BusinessIntro` | Available types | todo |
| `BusinessLocation` | Available types | todo |
| `BusinessOpeningHoursInterval` | Available types | todo |
| `BusinessOpeningHours` | Available types | todo |
| `UserRating` | Available types | todo |
| `AreaPosition` | Available types | todo |
| `TonNft` | Available types | todo |
| `TonNftAttribute` | Available types | todo |
| `TonWalletCardSticker` | Available types | todo |
| `TonWalletCard` | Available types | todo |
| `EmojiType` | Available types | todo |
| `EmojiTypeEmoji` | Available types | todo |
| `EmojiTypeCustomEmoji` | Available types | todo |
| `ChatShareTheme` | Available types | todo |
| `ChatShareThemeEmoji` | Available types | todo |
| `ChatShareThemeUniqueGift` | Available types | todo |
| `ChatShareThemeBackdrops` | Available types | todo |
| `ChatShareThemeBackdrop` | Available types | todo |
| `LocationAddress` | Available types | todo |
| `StoryAreaType` | Available types | todo |
| `StoryAreaTypeLocation` | Available types | todo |
| `StoryAreaTypeSuggestedReaction` | Available types | todo |
| `StoryAreaTypeLink` | Available types | todo |
| `StoryAreaTypeWeather` | Available types | todo |
| `StoryAreaTypeUniqueGift` | Available types | todo |
| `StoryArea` | Available types | todo |
| `ChatLocation` | Available types | todo |
| `ReactionType` | Available types | todo |
| `ReactionTypeEmoji` | Available types | todo |
| `ReactionTypeCustomEmoji` | Available types | todo |
| `ReactionTypePaid` | Available types | todo |
| `ReactionCount` | Available types | todo |
| `MessageReactionUpdated` | Available types | todo |
| `MessageReactionCountUpdated` | Available types | todo |
| `ForumTopic` | Available types | todo |
| `GiftBackground` | Available types | todo |
| `Gift` | Available types | todo |
| `Gifts` | Available types | todo |
| `UniqueGiftModel` | Available types | todo |
| `UniqueGiftSymbol` | Available types | todo |
| `UniqueGiftBackdropColors` | Available types | todo |
| `UniqueGiftBackdrop` | Available types | todo |
| `UniqueGiftColors` | Available types | todo |
| `UniqueGift` | Available types | todo |
| `GiftInfo` | Available types | todo |
| `UniqueGiftInfo` | Available types | todo |
| `OwnedGift` | Available types | todo |
| `OwnedGiftRegular` | Available types | todo |
| `OwnedGiftUnique` | Available types | todo |
| `OwnedGifts` | Available types | todo |
| `BotAccessSettings` | Available types | todo |
| `AcceptedGiftTypes` | Available types | todo |
| `StarAmount` | Available types | todo |
| `BotCommand` | Available types | todo |
| `BotCommandScope` | Available types | todo |
| `BotCommandScopeDefault` | Available types | todo |
| `BotCommandScopeAllPrivateChats` | Available types | todo |
| `BotCommandScopeAllGroupChats` | Available types | todo |
| `BotCommandScopeAllChatAdministrators` | Available types | todo |
| `BotCommandScopeChat` | Available types | todo |
| `BotCommandScopeChatAdministrators` | Available types | todo |
| `BotCommandScopeChatMember` | Available types | todo |
| `BotName` | Available types | todo |
| `BotDescription` | Available types | todo |
| `BotShortDescription` | Available types | todo |
| `MenuButton` | Available types | todo |
| `MenuButtonCommands` | Available types | todo |
| `MenuButtonWebApp` | Available types | todo |
| `MenuButtonDefault` | Available types | todo |
| `ChatBoostSource` | Available types | todo |
| `ChatBoostSourcePremium` | Available types | todo |
| `ChatBoostSourceGiftCode` | Available types | todo |
| `ChatBoostSourceGiveaway` | Available types | todo |
| `ChatBoost` | Available types | todo |
| `ChatBoostUpdated` | Available types | todo |
| `ChatBoostRemoved` | Available types | todo |
| `ChatOwnerLeft` | Available types | todo |
| `ChatOwnerChanged` | Available types | todo |
| `UserChatBoosts` | Available types | todo |
| `BusinessBotRights` | Available types | todo |
| `BusinessConnection` | Available types | todo |
| `BusinessMessagesDeleted` | Available types | todo |
| `SentWebAppMessage` | Available types | todo |
| `SentGuestMessage` | Available types | todo |
| `PreparedInlineMessage` | Available types | todo |
| `PreparedKeyboardButton` | Available types | todo |
| `ResponseParameters` | Available types | todo |
| `InputMedia` | Available types | todo |
| `InputMediaAnimation` | Available types | todo |
| `InputMediaAudio` | Available types | todo |
| `InputMediaDocument` | Available types | todo |
| `InputMediaLink` | Available types | todo |
| `InputMediaLivePhoto` | Available types | todo |
| `InputMediaLocation` | Available types | todo |
| `InputMediaPhoto` | Available types | todo |
| `InputMediaSticker` | Available types | todo |
| `InputMediaVenue` | Available types | todo |
| `InputMediaVideo` | Available types | todo |
| `InputMediaVoiceNote` | Available types | todo |
| `InputFile` | Available types | todo |
| `InputPaidMedia` | Available types | todo |
| `InputPaidMediaLivePhoto` | Available types | todo |
| `InputPaidMediaPhoto` | Available types | todo |
| `InputPaidMediaVideo` | Available types | todo |
| `InputProfilePhoto` | Available types | todo |
| `InputProfilePhotoStatic` | Available types | todo |
| `InputProfilePhotoAnimated` | Available types | todo |
| `InputStoryContent` | Available types | todo |
| `InputStoryContentPhoto` | Available types | todo |
| `InputStoryContentVideo` | Available types | todo |
| `Sticker` | Stickers | todo |
| `StickerSet` | Stickers | todo |
| `MaskPosition` | Stickers | todo |
| `InputSticker` | Stickers | todo |
| `RichMessage` | Rich messages | todo |
| `InputRichMessage` | Rich messages | todo |
| `InputRichMessageMedia` | Rich messages | todo |
| `RichMessageButton` | Rich messages | todo |
| `RichText` | Rich messages | todo |
| `RichTextBold` | Rich messages | todo |
| `RichTextItalic` | Rich messages | todo |
| `RichTextUnderline` | Rich messages | todo |
| `RichTextStrikethrough` | Rich messages | todo |
| `RichTextSpoiler` | Rich messages | todo |
| `RichTextDateTime` | Rich messages | todo |
| `RichTextTextMention` | Rich messages | todo |
| `RichTextSubscript` | Rich messages | todo |
| `RichTextSuperscript` | Rich messages | todo |
| `RichTextMarked` | Rich messages | todo |
| `RichTextCode` | Rich messages | todo |
| `RichTextCustomEmoji` | Rich messages | todo |
| `RichTextMathematicalExpression` | Rich messages | todo |
| `RichTextUrl` | Rich messages | todo |
| `RichTextEmailAddress` | Rich messages | todo |
| `RichTextPhoneNumber` | Rich messages | todo |
| `RichTextBankCardNumber` | Rich messages | todo |
| `RichTextTonAddress` | Rich messages | todo |
| `RichTextMention` | Rich messages | todo |
| `RichTextHashtag` | Rich messages | todo |
| `RichTextCashtag` | Rich messages | todo |
| `RichTextBotCommand` | Rich messages | todo |
| `RichTextButton` | Rich messages | todo |
| `RichTextAnchor` | Rich messages | todo |
| `RichTextAnchorLink` | Rich messages | todo |
| `RichTextReference` | Rich messages | todo |
| `RichTextReferenceLink` | Rich messages | todo |
| `RichBlockCaption` | Rich messages | todo |
| `RichBlockTableCell` | Rich messages | todo |
| `RichBlockListItem` | Rich messages | todo |
| `RichBlock` | Rich messages | todo |
| `RichBlockParagraph` | Rich messages | todo |
| `RichBlockSectionHeading` | Rich messages | todo |
| `RichBlockPreformatted` | Rich messages | todo |
| `RichBlockFooter` | Rich messages | todo |
| `RichBlockDivider` | Rich messages | todo |
| `RichBlockMathematicalExpression` | Rich messages | todo |
| `RichBlockAnchor` | Rich messages | todo |
| `RichBlockList` | Rich messages | todo |
| `RichBlockBlockQuotation` | Rich messages | todo |
| `RichBlockExpandableBlockQuotation` | Rich messages | todo |
| `RichBlockPullQuotation` | Rich messages | todo |
| `RichBlockCollage` | Rich messages | todo |
| `RichBlockSlideshow` | Rich messages | todo |
| `RichBlockTable` | Rich messages | todo |
| `RichBlockDetails` | Rich messages | todo |
| `RichBlockMap` | Rich messages | todo |
| `RichBlockButtons` | Rich messages | todo |
| `RichBlockAnimation` | Rich messages | todo |
| `RichBlockAudio` | Rich messages | todo |
| `RichBlockDocument` | Rich messages | todo |
| `RichBlockPhoto` | Rich messages | todo |
| `RichBlockVideo` | Rich messages | todo |
| `RichBlockVoiceNote` | Rich messages | todo |
| `RichBlockThinking` | Rich messages | todo |
| `InputRichBlockListItem` | Rich messages | todo |
| `InputRichBlock` | Rich messages | todo |
| `InputRichBlockParagraph` | Rich messages | todo |
| `InputRichBlockSectionHeading` | Rich messages | todo |
| `InputRichBlockPreformatted` | Rich messages | todo |
| `InputRichBlockFooter` | Rich messages | todo |
| `InputRichBlockDivider` | Rich messages | todo |
| `InputRichBlockMathematicalExpression` | Rich messages | todo |
| `InputRichBlockAnchor` | Rich messages | todo |
| `InputRichBlockList` | Rich messages | todo |
| `InputRichBlockBlockQuotation` | Rich messages | todo |
| `InputRichBlockExpandableBlockQuotation` | Rich messages | todo |
| `InputRichBlockPullQuotation` | Rich messages | todo |
| `InputRichBlockCollage` | Rich messages | todo |
| `InputRichBlockSlideshow` | Rich messages | todo |
| `InputRichBlockTable` | Rich messages | todo |
| `InputRichBlockDetails` | Rich messages | todo |
| `InputRichBlockMap` | Rich messages | todo |
| `InputRichBlockButtons` | Rich messages | todo |
| `InputRichBlockAnimation` | Rich messages | todo |
| `InputRichBlockAudio` | Rich messages | todo |
| `InputRichBlockDocument` | Rich messages | todo |
| `InputRichBlockPhoto` | Rich messages | todo |
| `InputRichBlockVideo` | Rich messages | todo |
| `InputRichBlockVoiceNote` | Rich messages | todo |
| `InputRichBlockThinking` | Rich messages | todo |
| `InlineQuery` | Inline mode | todo |
| `InlineQueryResultsButton` | Inline mode | todo |
| `InlineQueryResult` | Inline mode | todo |
| `InlineQueryResultArticle` | Inline mode | todo |
| `InlineQueryResultPhoto` | Inline mode | todo |
| `InlineQueryResultGif` | Inline mode | todo |
| `InlineQueryResultMpeg4Gif` | Inline mode | todo |
| `InlineQueryResultVideo` | Inline mode | todo |
| `InlineQueryResultAudio` | Inline mode | todo |
| `InlineQueryResultVoice` | Inline mode | todo |
| `InlineQueryResultDocument` | Inline mode | todo |
| `InlineQueryResultLocation` | Inline mode | todo |
| `InlineQueryResultVenue` | Inline mode | todo |
| `InlineQueryResultContact` | Inline mode | todo |
| `InlineQueryResultGame` | Inline mode | todo |
| `InlineQueryResultCachedPhoto` | Inline mode | todo |
| `InlineQueryResultCachedGif` | Inline mode | todo |
| `InlineQueryResultCachedMpeg4Gif` | Inline mode | todo |
| `InlineQueryResultCachedSticker` | Inline mode | todo |
| `InlineQueryResultCachedDocument` | Inline mode | todo |
| `InlineQueryResultCachedVideo` | Inline mode | todo |
| `InlineQueryResultCachedVoice` | Inline mode | todo |
| `InlineQueryResultCachedAudio` | Inline mode | todo |
| `InputMessageContent` | Inline mode | todo |
| `InputTextMessageContent` | Inline mode | todo |
| `InputRichMessageContent` | Inline mode | todo |
| `InputLocationMessageContent` | Inline mode | todo |
| `InputVenueMessageContent` | Inline mode | todo |
| `InputContactMessageContent` | Inline mode | todo |
| `InputInvoiceMessageContent` | Inline mode | todo |
| `InputWidgetMessageContent` | Inline mode | todo |
| `InputSharedWidgetMessageContent` | Inline mode | todo |
| `ChosenInlineResult` | Inline mode | todo |
| `LabeledPrice` | Payments | todo |
| `Invoice` | Payments | todo |
| `ShippingAddress` | Payments | todo |
| `OrderInfo` | Payments | todo |
| `ShippingOption` | Payments | todo |
| `SuccessfulPayment` | Payments | todo |
| `RefundedPayment` | Payments | todo |
| `ShippingQuery` | Payments | todo |
| `PreCheckoutQuery` | Payments | todo |
| `PaidMediaPurchased` | Payments | todo |
| `RevenueWithdrawalState` | Payments | todo |
| `RevenueWithdrawalStatePending` | Payments | todo |
| `RevenueWithdrawalStateSucceeded` | Payments | todo |
| `RevenueWithdrawalStateFailed` | Payments | todo |
| `AffiliateInfo` | Payments | todo |
| `TransactionPartner` | Payments | todo |
| `TransactionPartnerUser` | Payments | todo |
| `TransactionPartnerChat` | Payments | todo |
| `TransactionPartnerAffiliateProgram` | Payments | todo |
| `TransactionPartnerFragment` | Payments | todo |
| `TransactionPartnerTelegramAds` | Payments | todo |
| `TransactionPartnerTelegramApi` | Payments | todo |
| `TransactionPartnerOther` | Payments | todo |
| `StarTransaction` | Payments | todo |
| `StarTransactions` | Payments | todo |
| `PassportData` | Telegram Passport | todo |
| `PassportFile` | Telegram Passport | todo |
| `EncryptedPassportElement` | Telegram Passport | todo |
| `EncryptedCredentials` | Telegram Passport | todo |
| `PassportElementError` | Telegram Passport | todo |
| `PassportElementErrorDataField` | Telegram Passport | todo |
| `PassportElementErrorFrontSide` | Telegram Passport | todo |
| `PassportElementErrorReverseSide` | Telegram Passport | todo |
| `PassportElementErrorSelfie` | Telegram Passport | todo |
| `PassportElementErrorFile` | Telegram Passport | todo |
| `PassportElementErrorFiles` | Telegram Passport | todo |
| `PassportElementErrorTranslationFile` | Telegram Passport | todo |
| `PassportElementErrorTranslationFiles` | Telegram Passport | todo |
| `PassportElementErrorUnspecified` | Telegram Passport | todo |
| `Game` | Games | todo |
| `CallbackGame` | Games | todo |
| `GameHighScore` | Games | todo |

## TL groups (layer 238)

All constructors and functions are generated, so status is tracked per group.

| Group | Constructors | Functions | Status |
|---|---|---|---|
| `(root)` | 1432 | 15 | todo |
| `account` | 41 | 129 | todo |
| `aicompose` | 2 | 8 | todo |
| `auth` | 29 | 30 | todo |
| `bots` | 6 | 45 | todo |
| `channels` | 8 | 59 | todo |
| `chatlists` | 5 | 11 | todo |
| `communities` | 2 | 9 | todo |
| `contacts` | 13 | 30 | todo |
| `ephemeral` | 2 | 8 | todo |
| `feed` | 8 | 15 | todo |
| `folders` | 0 | 1 | todo |
| `fragment` | 1 | 1 | todo |
| `help` | 32 | 25 | todo |
| `langpack` | 0 | 5 | todo |
| `messages` | 99 | 274 | todo |
| `payments` | 44 | 85 | todo |
| `phone` | 8 | 43 | todo |
| `photos` | 3 | 5 | todo |
| `premium` | 3 | 5 | todo |
| `smsjobs` | 2 | 7 | todo |
| `stats` | 6 | 8 | todo |
| `stickers` | 1 | 11 | todo |
| `storage` | 10 | 0 | todo |
| `stories` | 11 | 33 | todo |
| `test` | 0 | 2 | todo |
| `toncenter` | 2 | 2 | todo |
| `updates` | 8 | 3 | todo |
| `upload` | 5 | 8 | todo |
| `users` | 5 | 7 | todo |
| `wallet` | 15 | 29 | todo |

## aiogram 3.34.0 features

| Feature | aiogram location | Phase | Status |
|---|---|---|---|
| Bot client, default properties, custom API server (local Bot API) | `client/` | 2 | todo |
| HTTP session and request middlewares | `client/session/` | 2 | todo |
| File upload (path, bytes, URL, file_id) and download | `types/input_file, client/bot` | 2 | todo |
| Typed errors, including retry-after and chat migration | `exceptions.py` | 2 | todo |
| Enums: `bot_command_scope_type`, `bot_subscription_updated_state`, `button_style`, `chat_action`, `chat_boost_source_type`, `chat_member_status`, `chat_type`, `content_type`, `currency`, `dice_emoji`, `encrypted_passport_element`, `inline_query_result_type`, `input_media_type`, `input_paid_media_type`, `input_profile_photo_type`, `input_rich_block_type`, `input_story_content_type`, `keyboard_button_poll_type_type`, `mask_position_point`, `menu_button_type`, `message_entity_type`, `message_origin_type`, `owned_gift_type`, `paid_media_type`, `parse_mode`, `passport_element_error_type`, `poll_type`, `reaction_type_type`, `revenue_withdrawal_state_type`, `rich_block_type`, `rich_text_type`, `sticker_format`, `sticker_type`, `story_area_type_type`, `topic_icon_color`, `transaction_partner_type`, `transaction_partner_user_transaction_type_enum`, `update_type` | `enums/` | 2 | todo |
| Router tree with nested routers | `dispatcher/router.py` | 3 | todo |
| Dispatcher, long polling, several bots in one process | `dispatcher/dispatcher.py` | 3 | todo |
| Allowed-updates resolution from registered handlers | `utils, dispatcher` | 3 | todo |
| Outer and inner middlewares: `base`, `data`, `error`, `manager`, `user_context` | `dispatcher/middlewares/` | 3 | todo |
| Handler data injection and flags | `dispatcher/event, flags.py` | 3 | todo |
| Filters: `base`, `callback_data`, `chat_member_updated`, `command`, `exception`, `logic`, `magic_data`, `state` | `filters/` | 3 | todo |
| Magic filter `F` | `utils/magic_filter.py` | 3 | todo |
| Class-based handlers: `base`, `callback_query`, `chat_member`, `chosen_inline_result`, `error`, `inline_query`, `message`, `poll`, `pre_checkout_query`, `shipping_query` | `handlers/` | 3 | todo |
| Error handlers and exception filters | `filters/exception.py` | 3 | todo |
| FSM context, states, strategies | `fsm/` | 3 | todo |
| Scenes and wizards | `fsm/scene.py` | 3 | todo |
| FSM storage: `base`, `memory`, `mongo`, `pymongo`, `redis` (plus SQLite and PostgreSQL) | `fsm/storage/` | 3 | todo |
| Event isolation (per-chat locking) | `fsm/storage/` | 3 | todo |
| Webhook server, secret token, IP allow-list | `webhook/` | 3 | todo |
| Utilities: `auth_widget`, `backoff`, `callback_answer`, `chat_action`, `chat_member`, `class_attrs_resolver`, `deep_linking`, `formatting`, `keyboard`, `link`, `magic_filter`, `markdown`, `media_group`, `mixins`, `payload`, `serialization`, `text_decorations`, `token`, `warnings`, `web_app`, `web_app_signature` | `utils/` | 3 | todo |
| i18n | `utils/i18n/` | 3 | todo |
| Test toolkit (mock bot and update feeder): `actors`, `blueprint`, `calls`, `defaults`, `environment`, `errors`, `flood`, `markup`, `modeling`, `mounting`, `overrides`, `plugin`, `rejections`, `rich`, `routing`, `session`, `synthesis`, `waiting`, `world` | `test/` | 3 | todo |

## Kurigram 2.2.28 features

| Feature | Kurigram location | Phase | Status |
|---|---|---|---|
| TCP transports: abridged, intermediate, padded intermediate, full, obfuscated variants | `connection/transport/tcp` | 4 | todo |
| SOCKS4, SOCKS5 and HTTP proxies | `connection/proxy.py` | 4 | todo |
| MTProxy, including fake-TLS secrets | `crypto/faketls.py` | 5 | todo |
| Auth key creation, RSA_PAD, DH checks | `session/auth.py` | 4 | todo |
| MTProto 2.0 encryption, salts, acks, containers, gzip | `session/, crypto/` | 4 | todo |
| Multi-DC sessions, DC migration, media sessions | `session/` | 5 | todo |
| Sign-in: phone code, 2FA (SRP), QR, bot token, sign-up flows | `methods/auth, qrlogin.py` | 5 | todo |
| Session storage: file, memory, exportable string | `storage/` | 5 | todo |
| Peer cache and access hashes | `storage/, methods/advanced` | 5 | todo |
| Update handling with gap recovery (getDifference) | `client.py, dispatcher.py` | 5 | todo |
| Raw API: invoke any TL function | `methods/advanced/invoke` | 4 | todo |
| Parallel upload and download, streaming, CDN DCs | `methods/messages, client.py` | 6 | todo |
| HTML and Markdown parsers and unparsers | `parser/` | 3 | todo |
| Bot API compatible file_id codec | `file_id.py` | 6 | todo |
| Decorators and handler groups, stop and continue propagation | `methods/decorators, dispatcher.py` | 5 | todo |
| Smart plugins (Blood has no dynamic import; use compile-time registration) | `client.py` | 5 | todo |
| Built-in filters | `filters.py` | 5 | todo |
| FloodWait auto-sleep, typed RPC errors | `errors/` | 4 | todo |
| idle, compose (run several clients) | `methods/utilities` | 5 | todo |
| Handlers: `business_connection_handler`, `business_message_handler`, `callback_query_handler`, `chat_boost_handler`, `chat_join_request_handler`, `chat_member_updated_handler`, `chosen_inline_result_handler`, `connect_handler`, `deleted_business_messages_handler`, `deleted_messages_handler`, `disconnect_handler`, `edited_business_message_handler`, `edited_message_handler`, `error_handler`, `guest_message_handler`, `inline_query_handler`, `managed_bot_updated_handler`, `message_handler`, `message_reaction_count_handler`, `message_reaction_handler`, `poll_handler`, `pre_checkout_query_handler`, `purchased_paid_media_handler`, `raw_update_handler`, `shared_widget_query_handler`, `shipping_query_handler`, `start_handler`, `stop_handler`, `stopped_message_generation_handler`, `story_handler`, `user_status_handler`, `widget_query_handler` | `handlers/` | 5 | todo |

### Kurigram high-level methods

#### account (10)

| Method | Status |
|---|---|
| `add_profile_audio` | todo |
| `get_account_ttl` | todo |
| `get_global_privacy_settings` | todo |
| `get_privacy` | todo |
| `remove_profile_audio` | todo |
| `set_account_ttl` | todo |
| `set_global_privacy_settings` | todo |
| `set_inactive_session_ttl` | todo |
| `set_privacy` | todo |
| `set_profile_audio_position` | todo |

#### advanced (5)

| Method | Status |
|---|---|
| `get_app_config` | todo |
| `invoke` | todo |
| `recover_gaps` | todo |
| `resolve_peer` | todo |
| `save_file` | todo |

#### auth (19)

| Method | Status |
|---|---|
| `accept_terms_of_service` | todo |
| `change_phone_number` | todo |
| `check_password` | todo |
| `connect` | todo |
| `disconnect` | todo |
| `get_active_sessions` | todo |
| `get_password_hint` | todo |
| `initialize` | todo |
| `log_out` | todo |
| `recover_password` | todo |
| `resend_phone_number_code` | todo |
| `reset_session` | todo |
| `reset_sessions` | todo |
| `send_phone_number_code` | todo |
| `send_recovery_code` | todo |
| `sign_in` | todo |
| `sign_in_bot` | todo |
| `sign_up` | todo |
| `terminate` | todo |

#### bots (49)

| Method | Status |
|---|---|
| `answer_callback_query` | todo |
| `answer_chat_join_request_query` | todo |
| `answer_guest_query` | todo |
| `answer_inline_query` | todo |
| `answer_pre_checkout_query` | todo |
| `answer_shipping_query` | todo |
| `answer_web_app_query` | todo |
| `answer_widget_query` | todo |
| `check_bot_username` | todo |
| `create_bot` | todo |
| `create_invoice_link` | todo |
| `delete_bot_commands` | todo |
| `delete_ephemeral_message` | todo |
| `edit_bot_profile_widget_chat_data` | todo |
| `edit_bot_profile_widget_data` | todo |
| `edit_ephemeral_message_caption` | todo |
| `edit_ephemeral_message_media` | todo |
| `edit_ephemeral_message_reply_markup` | todo |
| `edit_ephemeral_message_text` | todo |
| `edit_user_star_subscription` | todo |
| `get_bot_commands` | todo |
| `get_bot_default_privileges` | todo |
| `get_bot_info_description` | todo |
| `get_bot_info_short_description` | todo |
| `get_bot_name` | todo |
| `get_bot_profile_widget_public_data` | todo |
| `get_bot_profile_widget_query_answer` | todo |
| `get_chat_menu_button` | todo |
| `get_game_high_scores` | todo |
| `get_inline_bot_results` | todo |
| `get_managed_bot_access_settings` | todo |
| `get_managed_bot_token` | todo |
| `get_owned_bots` | todo |
| `refund_star_payment` | todo |
| `replace_managed_bot_token` | todo |
| `request_callback_answer` | todo |
| `send_chat_join_request_web_app` | todo |
| `send_game` | todo |
| `send_inline_bot_result` | todo |
| `send_invoice` | todo |
| `set_bot_commands` | todo |
| `set_bot_default_privileges` | todo |
| `set_bot_info_description` | todo |
| `set_bot_info_short_description` | todo |
| `set_bot_name` | todo |
| `set_chat_menu_button` | todo |
| `set_game_score` | todo |
| `set_managed_bot_access_settings` | todo |
| `set_my_settings` | todo |

#### business (5)

| Method | Status |
|---|---|
| `delete_business_messages` | todo |
| `get_business_account_gifts` | todo |
| `get_business_account_star_balance` | todo |
| `get_business_connection` | todo |
| `transfer_business_account_stars` | todo |

#### chats (87)

| Method | Status |
|---|---|
| `add_chat_members` | todo |
| `archive_chats` | todo |
| `ban_chat_member` | todo |
| `close_forum_topic` | todo |
| `create_channel` | todo |
| `create_folder` | todo |
| `create_folder_invite_link` | todo |
| `create_forum_topic` | todo |
| `create_group` | todo |
| `create_supergroup` | todo |
| `delete_all_message_reactions` | todo |
| `delete_channel` | todo |
| `delete_chat_photo` | todo |
| `delete_folder` | todo |
| `delete_folder_invite_link` | todo |
| `delete_forum_topic` | todo |
| `delete_message_reaction` | todo |
| `delete_supergroup` | todo |
| `delete_user_history` | todo |
| `edit_folder` | todo |
| `edit_folder_invite_link` | todo |
| `edit_forum_topic` | todo |
| `get_chat` | todo |
| `get_chat_event_log` | todo |
| `get_chat_member` | todo |
| `get_chat_members` | todo |
| `get_chat_members_count` | todo |
| `get_chat_online_count` | todo |
| `get_chat_settings` | todo |
| `get_chat_share_theme_backdrops` | todo |
| `get_chats_for_folder_invite_link` | todo |
| `get_dialogs` | todo |
| `get_dialogs_count` | todo |
| `get_direct_messages_topics` | todo |
| `get_direct_messages_topics_by_id` | todo |
| `get_folder_invite_links` | todo |
| `get_folders` | todo |
| `get_forum_topics` | todo |
| `get_forum_topics_by_id` | todo |
| `get_personal_channels` | todo |
| `get_send_as_chats` | todo |
| `get_similar_channels` | todo |
| `get_suitable_discussion_chats` | todo |
| `get_top_chats` | todo |
| `hide_general_forum_topic` | todo |
| `join_chat` | todo |
| `join_folder` | todo |
| `leave_chat` | todo |
| `leave_folder` | todo |
| `mark_chat_unread` | todo |
| `pin_chat_message` | todo |
| `pin_forum_topic` | todo |
| `process_chat_has_protected_content_disable_request` | todo |
| `promote_chat_member` | todo |
| `reopen_forum_topic` | todo |
| `reorder_active_usernames` | todo |
| `reorder_folders` | todo |
| `restrict_chat_member` | todo |
| `set_administrator_title` | todo |
| `set_chat_accent_color` | todo |
| `set_chat_description` | todo |
| `set_chat_direct_messages_group` | todo |
| `set_chat_discussion_group` | todo |
| `set_chat_member_tag` | todo |
| `set_chat_permissions` | todo |
| `set_chat_photo` | todo |
| `set_chat_profile_accent_color` | todo |
| `set_chat_protected_content` | todo |
| `set_chat_title` | todo |
| `set_chat_ttl` | todo |
| `set_chat_username` | todo |
| `set_main_profile_tab` | todo |
| `set_send_as_chat` | todo |
| `set_slow_mode` | todo |
| `set_upgraded_gift_colors` | todo |
| `toggle_folder_tags` | todo |
| `toggle_forum_topics` | todo |
| `toggle_join_to_send` | todo |
| `transfer_chat_ownership` | todo |
| `unarchive_chats` | todo |
| `unban_chat_member` | todo |
| `unhide_general_forum_topic` | todo |
| `unpin_all_chat_messages` | todo |
| `unpin_all_forum_topic_messages` | todo |
| `unpin_chat_message` | todo |
| `unpin_forum_topic` | todo |
| `update_chat_notifications` | todo |

#### contacts (8)

| Method | Status |
|---|---|
| `add_contact` | todo |
| `delete_contacts` | todo |
| `get_blocked_message_senders` | todo |
| `get_contacts` | todo |
| `get_contacts_count` | todo |
| `import_contacts` | todo |
| `search_contacts` | todo |
| `set_contact_note` | todo |

#### decorators (34)

| Method | Status |
|---|---|
| `handler_type` | todo |
| `on_business_connection` | todo |
| `on_business_message` | todo |
| `on_callback_query` | todo |
| `on_chat_boost` | todo |
| `on_chat_join_request` | todo |
| `on_chat_member_updated` | todo |
| `on_chosen_inline_result` | todo |
| `on_connect` | todo |
| `on_deleted_business_messages` | todo |
| `on_deleted_messages` | todo |
| `on_disconnect` | todo |
| `on_edited_business_message` | todo |
| `on_edited_message` | todo |
| `on_error` | todo |
| `on_guest_message` | todo |
| `on_inline_query` | todo |
| `on_managed_bot` | todo |
| `on_message` | todo |
| `on_message_reaction` | todo |
| `on_message_reaction_count` | todo |
| `on_poll` | todo |
| `on_pre_checkout_query` | todo |
| `on_purchased_paid_media` | todo |
| `on_raw_update` | todo |
| `on_shared_widget_query` | todo |
| `on_shipping_query` | todo |
| `on_start` | todo |
| `on_stop` | todo |
| `on_stopped_message_generation` | todo |
| `on_story` | todo |
| `on_user_status` | todo |
| `on_widget_query` | todo |
| `unbound_arguments` | todo |

#### folders (1)

| Method | Status |
|---|---|
| `check_chat_folder_invite_link` | todo |

#### invite_links (17)

| Method | Status |
|---|---|
| `approve_all_chat_join_requests` | todo |
| `approve_chat_join_request` | todo |
| `create_chat_invite_link` | todo |
| `decline_all_chat_join_requests` | todo |
| `decline_chat_join_request` | todo |
| `delete_chat_admin_invite_links` | todo |
| `delete_chat_invite_link` | todo |
| `edit_chat_invite_link` | todo |
| `export_chat_invite_link` | todo |
| `get_chat_admin_invite_links` | todo |
| `get_chat_admin_invite_links_count` | todo |
| `get_chat_admins_with_invite_links` | todo |
| `get_chat_invite_link` | todo |
| `get_chat_invite_link_joiners` | todo |
| `get_chat_invite_link_joiners_count` | todo |
| `get_chat_join_requests` | todo |
| `revoke_chat_invite_link` | todo |

#### messages (91)

| Method | Status |
|---|---|
| `add_checklist_tasks` | todo |
| `add_poll_option` | todo |
| `add_to_gifs` | todo |
| `approve_suggested_post` | todo |
| `compose_text_with_ai` | todo |
| `copy_media_group` | todo |
| `copy_message` | todo |
| `decline_suggested_post` | todo |
| `delete_chat_history` | todo |
| `delete_direct_messages_chat_topic_history` | todo |
| `delete_messages` | todo |
| `delete_poll_option` | todo |
| `download_media` | todo |
| `edit_inline_caption` | todo |
| `edit_inline_media` | todo |
| `edit_inline_reply_markup` | todo |
| `edit_inline_text` | todo |
| `edit_message_caption` | todo |
| `edit_message_checklist` | todo |
| `edit_message_media` | todo |
| `edit_message_reply_markup` | todo |
| `edit_message_text` | todo |
| `edit_message_widget_data` | todo |
| `edit_shared_widget_data` | todo |
| `fix_text_with_ai` | todo |
| `forward_media_group` | todo |
| `forward_messages` | todo |
| `get_available_effects` | todo |
| `get_chat_history` | todo |
| `get_chat_history_count` | todo |
| `get_direct_messages_chat_topic_history` | todo |
| `get_discussion_message` | todo |
| `get_discussion_replies` | todo |
| `get_discussion_replies_count` | todo |
| `get_main_web_app` | todo |
| `get_media_group` | todo |
| `get_messages` | todo |
| `get_scheduled_messages` | todo |
| `get_user_personal_chat_messages` | todo |
| `get_web_app_link_url` | todo |
| `get_web_app_url` | todo |
| `mark_checklist_tasks_as_done` | todo |
| `open_web_app` | todo |
| `read_chat_history` | todo |
| `read_mentions` | todo |
| `read_reactions` | todo |
| `retract_vote` | todo |
| `search_global` | todo |
| `search_global_count` | todo |
| `search_messages` | todo |
| `search_messages_count` | todo |
| `search_posts` | todo |
| `search_posts_count` | todo |
| `send_animation` | todo |
| `send_audio` | todo |
| `send_cached_media` | todo |
| `send_chat_action` | todo |
| `send_checklist` | todo |
| `send_contact` | todo |
| `send_dice` | todo |
| `send_document` | todo |
| `send_live_photo` | todo |
| `send_location` | todo |
| `send_media_group` | todo |
| `send_message` | todo |
| `send_message_draft` | todo |
| `send_paid_media` | todo |
| `send_paid_reaction` | todo |
| `send_photo` | todo |
| `send_poll` | todo |
| `send_reaction` | todo |
| `send_rich_message` | todo |
| `send_rich_message_draft` | todo |
| `send_screenshot_notification` | todo |
| `send_shared_widget` | todo |
| `send_sticker` | todo |
| `send_venue` | todo |
| `send_video` | todo |
| `send_video_note` | todo |
| `send_voice` | todo |
| `send_web_page` | todo |
| `send_widget` | todo |
| `set_direct_messages_chat_topic_is_marked_as_unread` | todo |
| `start_bot` | todo |
| `stop_poll` | todo |
| `stream_media` | todo |
| `summarize_message` | todo |
| `translate_message_text` | todo |
| `translate_text` | todo |
| `view_messages` | todo |
| `vote_poll` | todo |

#### newsfeed (11)

| Method | Status |
|---|---|
| `click_newsfeed_sponsored_message` | todo |
| `get_newsfeed` | todo |
| `get_newsfeed_interest_categories` | todo |
| `get_newsfeed_sponsored_messages` | todo |
| `get_recommended_newsfeed` | todo |
| `read_newsfeed` | todo |
| `report_newsfeed_sponsored_message` | todo |
| `search_recommended_newsfeed` | todo |
| `set_newsfeed_interest_categories` | todo |
| `set_newsfeed_message_interest` | todo |
| `view_newsfeed_sponsored_message` | todo |

#### password (3)

| Method | Status |
|---|---|
| `change_cloud_password` | todo |
| `enable_cloud_password` | todo |
| `remove_cloud_password` | todo |

#### payments (45)

| Method | Status |
|---|---|
| `add_collection_gifts` | todo |
| `apply_gift_code` | todo |
| `buy_gift_upgrade` | todo |
| `check_gift_code` | todo |
| `convert_gift_to_stars` | todo |
| `craft_gift` | todo |
| `create_gift_collection` | todo |
| `delete_gift` | todo |
| `delete_gift_collection` | todo |
| `drop_gift_original_details` | todo |
| `edit_star_subscription` | todo |
| `get_available_gifts` | todo |
| `get_chat_gifts` | todo |
| `get_chat_gifts_count` | todo |
| `get_gift_auction_state` | todo |
| `get_gift_collections` | todo |
| `get_gift_upgrade_preview` | todo |
| `get_gift_upgrade_variants` | todo |
| `get_gifts_for_crafting` | todo |
| `get_payment_form` | todo |
| `get_stars_balance` | todo |
| `get_ton_balance` | todo |
| `get_upgraded_gift` | todo |
| `get_upgraded_gift_value_info` | todo |
| `gift_premium_with_stars` | todo |
| `hide_gift` | todo |
| `increase_gift_auction_bid` | todo |
| `place_gift_auction_bid` | todo |
| `process_gift_purchase_offer` | todo |
| `remove_collection_gifts` | todo |
| `reorder_collection_gifts` | todo |
| `reorder_gift_collections` | todo |
| `reuse_star_subscription` | todo |
| `search_gifts_for_resale` | todo |
| `send_gift` | todo |
| `send_gift_purchase_offer` | todo |
| `send_payment_form` | todo |
| `send_resold_gift` | todo |
| `set_gift_collection_name` | todo |
| `set_gift_resale_price` | todo |
| `set_pinned_gifts` | todo |
| `show_gift` | todo |
| `suggest_birthday` | todo |
| `transfer_gift` | todo |
| `upgrade_gift` | todo |

#### phone (1)

| Method | Status |
|---|---|
| `get_call_members` | todo |

#### premium (3)

| Method | Status |
|---|---|
| `apply_boost` | todo |
| `get_boosts` | todo |
| `get_boosts_status` | todo |

#### stickers (28)

| Method | Status |
|---|---|
| `add_favorite_sticker` | todo |
| `add_recent_sticker` | todo |
| `add_sticker_to_set` | todo |
| `change_sticker_set` | todo |
| `clear_recent_stickers` | todo |
| `create_new_sticker_set` | todo |
| `delete_sticker_from_set` | todo |
| `delete_sticker_set` | todo |
| `get_custom_emoji_stickers` | todo |
| `get_favorite_stickers` | todo |
| `get_owned_sticker_sets` | todo |
| `get_recent_stickers` | todo |
| `get_sticker_set` | todo |
| `get_suggested_sticker_set_name` | todo |
| `remove_favorite_sticker` | todo |
| `remove_recent_sticker` | todo |
| `reorder_installed_sticker_sets` | todo |
| `replace_sticker_in_set` | todo |
| `search_sticker_sets` | todo |
| `search_stickers` | todo |
| `set_custom_emoji_sticker_set_thumbnail` | todo |
| `set_sticker_emoji_list` | todo |
| `set_sticker_keywords` | todo |
| `set_sticker_mask_position` | todo |
| `set_sticker_position_in_set` | todo |
| `set_sticker_set_thumbnail` | todo |
| `set_sticker_set_title` | todo |
| `upload_sticker_file` | todo |

#### stories (21)

| Method | Status |
|---|---|
| `can_post_stories` | todo |
| `copy_story` | todo |
| `delete_stories` | todo |
| `edit_story_caption` | todo |
| `edit_story_media` | todo |
| `edit_story_privacy` | todo |
| `enable_stealth_mode` | todo |
| `forward_story` | todo |
| `get_all_stories` | todo |
| `get_archived_stories` | todo |
| `get_chat_stories` | todo |
| `get_pinned_stories` | todo |
| `get_stories` | todo |
| `get_story_views` | todo |
| `hide_chat_stories` | todo |
| `pin_chat_stories` | todo |
| `read_chat_stories` | todo |
| `send_story` | todo |
| `show_chat_stories` | todo |
| `unpin_chat_stories` | todo |
| `view_stories` | todo |

#### users (19)

| Method | Status |
|---|---|
| `block_user` | todo |
| `check_username` | todo |
| `delete_profile_photos` | todo |
| `get_chat_audios` | todo |
| `get_chat_audios_count` | todo |
| `get_chat_photos` | todo |
| `get_chat_photos_count` | todo |
| `get_common_chats` | todo |
| `get_default_emoji_statuses` | todo |
| `get_me` | todo |
| `get_users` | todo |
| `set_emoji_status` | todo |
| `set_personal_channel` | todo |
| `set_profile_photo` | todo |
| `set_username` | todo |
| `unblock_user` | todo |
| `update_birthday` | todo |
| `update_profile` | todo |
| `update_status` | todo |

#### utilities (10)

| Method | Status |
|---|---|
| `add_handler` | todo |
| `compose` | todo |
| `export_session_string` | todo |
| `idle` | todo |
| `remove_handler` | todo |
| `restart` | todo |
| `run` | todo |
| `start` | todo |
| `stop` | todo |
| `stop_transmission` | todo |

#### wallet (9)

| Method | Status |
|---|---|
| `create_user_wallet` | todo |
| `delete_ton_wallet` | todo |
| `get_address_ton_wallet` | todo |
| `get_ton_wallet_ownership_proof_challenge` | todo |
| `get_ton_wallet_stake_transaction` | todo |
| `get_ton_wallet_staking_info` | todo |
| `get_ton_wallet_unstake_transaction` | todo |
| `get_user_ton_wallet_addresses` | todo |
| `replace_ton_wallet` | todo |
