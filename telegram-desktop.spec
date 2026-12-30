%global upstream_github telegramdesktop
%global upstream_name tdesktop
%global lastversion_tag v%{version}
%global lastversion_dir %{upstream_name}-%{version}

%global lastversion_having_asset "Linux 64 bit: Binary"

%global debug_package %{nil}

Summary:	Telegram is a new era of messaging
Name:		telegram-desktop
Version:    7.6.0
Release: 1%{?dist}

Group:		Applications/Internet
License:	GPLv3
URL:		https://github.com/%{upstream_github}/%{upstream_name}
Source1:	%{url}/releases/download/%{lastversion_tag}/td-setup-linux-x64-%{version}.tar.xz

Source2:	telegram.png
Source3:	telegram.desktop
Source4:	%{name}.appdata.xml

BuildRequires:	desktop-file-utils
%if (0%{?suse_version})
BuildRequires:	appstream-glib
%else
BuildRequires:	libappstream-glib
%endif

# This package is only for x86_64
ExclusiveArch:	x86_64


%description
Telegram is a messaging app with a focus on speed and security, it’s super
fast, simple and free. You can use Telegram on all your devices at the same
time — your messages sync seamlessly across any of your phones, tablets or
computers.

With Telegram, you can send messages, photos, videos and files of any type
(doc, zip, mp3, etc), as well as create groups for up to 200 people. You can
write to your phone contacts and find people by their usernames. As a result,
Telegram is like SMS and email combined — and can take care of all your
personal or business messaging needs.


%prep
%setup -T -b 1 -q -n Telegram


%build
# nothing to build

%install
mkdir -p %{buildroot}%{_datadir}/%{name}
mkdir -p %{buildroot}%{_datadir}/pixmaps
mkdir -p %{buildroot}%{_datadir}/applications
mkdir -p %{buildroot}%{_bindir}

# cp -arf ./Telegram %{buildroot}%{_datadir}/%{name}/telegram
# cp -arf ./Updater %{buildroot}%{_datadir}/%{name}/updater
install -Dpm0644 %{SOURCE2} \
  %{buildroot}%{_datadir}/pixmaps/telegram.png

# ln -s %{_datadir}/%{name}/telegram %{buildroot}%{_bindir}/telegram

install -D -m0755 ./Telegram %{buildroot}%{_bindir}/telegram

install -D -m0644 %{SOURCE3} %{buildroot}%{_datadir}/%{name}.desktop

desktop-file-install \
	--add-category="Network" \
	--delete-original \
	--dir=%{buildroot}%{_datadir}/applications \
	%{buildroot}%{_datadir}/%{name}.desktop

install -D -m0644 %{SOURCE4} %{buildroot}%{_datadir}/appdata/%{name}.appdata.xml
appstream-util validate-relax --nonet %{buildroot}%{_datadir}/appdata/%{name}.appdata.xml


%files
%{_bindir}/telegram
%dir %{_datadir}/%{name}
#%%{_datadir}/%%{name}/telegram
#%%{_datadir}/%%{name}/updater
%{_datadir}/applications/telegram-desktop.desktop
%{_datadir}/pixmaps/telegram.png
%{_datadir}/appdata/%{name}.appdata.xml

%changelog
* Wed Dec 30 2026 Danila Vershinin <info@getpagespeed.com> - 7.6.0-1
- Undo deletion of chats, messages, and other actions.
- New Plain style for chat display in settings.
- Record video messages in various shapes with Premium.
- Link collectible usernames to profiles and channels.
- Connect AI provider keys to AI agent bots.
- Export chat data with customizable date ranges.
- Enhanced call controls with microphone and camera shortcuts.


* Wed Dec 23 2026 Danila Vershinin <info@getpagespeed.com> - 7.5.4-1
- Archive, mute, or delete multiple chats at once.
- Export chat history from forums or topics.
- Pause animated profile pictures in Power Usage settings.
- Confirmation prompt for making public channels private.
- Faster reconnection after sleep or network changes.
- Fix for missing messages during chat list loading.
- Numerous crash fixes and general bug improvements.


* Wed Dec 16 2026 Danila Vershinin <info@getpagespeed.com> - 7.5.3-1
- Added on-chain gift crafting from the craft list.
- Improved voice message recording without muted starts.
- Fixed multiple crashes and various bugs.


* Wed Dec 09 2026 Danila Vershinin <info@getpagespeed.com> - 7.5.2-1
- Added folder-based organization for News channels.
- Introduced automatic translation for For You posts.
- News can now be opened in a separate window.
- Implemented various crash fixes and bug improvements.


* Sat Dec 05 2026 Danila Vershinin <info@getpagespeed.com> - 7.5.1-1
- Add volume slider to call audio menu.
- Fix launching issues on Windows 7.
- Correct Replies and forum topic icons in macOS title.
- Implement various crash fixes and bug resolutions.


* Fri Dec 04 2026 Danila Vershinin <info@getpagespeed.com> - 7.5.0-1
- Added support for reading posts from channels in News.
- Introduced voice message dictation feature.
- Enabled staking Grams in the Money section.
- HTML profile pages for bots are now available.
- App sound can be shared during one-to-one screen shares.
- Numerous crash fixes and general bug improvements.


* Fri Nov 27 2026 Danila Vershinin <info@getpagespeed.com> - 7.4.7-1
- Add music feature to stories.
- Cancel story uploads directly from stories list.
- Enhance text rendering on Windows.
- Implement several crash fixes.
- Address various bug fixes and minor improvements.


* Tue Nov 24 2026 Danila Vershinin <info@getpagespeed.com> - 7.4.6-1
- Added on-chain gifts offers and sales feature.
- Introduced memory safe HTML widgets for improved security.
- Enabled drafting and posting of stories.
- Implemented bot preview for stories.


* Sat Nov 14 2026 Danila Vershinin <info@getpagespeed.com> - 7.4.4-1
- Bug fixes to enhance application stability.
- Minor improvements for better user experience.


* Fri Nov 13 2026 Danila Vershinin <info@getpagespeed.com> - 7.4.3-1
- Bug fixes to enhance application stability.
- Minor improvements for better user experience.


* Thu Nov 12 2026 Danila Vershinin <info@getpagespeed.com> - 7.4.2-1
- Bug fixes to enhance application stability.
- Minor improvements for better user experience.


* Sat Nov 07 2026 Danila Vershinin <info@getpagespeed.com> - 7.4.1-1
- Fix crash on launch for some Windows systems.
- Implement various bug fixes and minor improvements.


* Fri Nov 06 2026 Danila Vershinin <info@getpagespeed.com> - 7.4.0-1
- Added support for HTML widgets in bots.
- Improved performance and stability across various platforms.
- Fixed several minor bugs and issues.
- Updated translations for better localization.
- Enhanced security measures for user data protection.


* Thu Nov 05 2026 Danila Vershinin <info@getpagespeed.com> - 7.3.5-1
- Request camera and microphone access in mini apps on Windows and macOS.
- Resolve custom download folder settings reset issue.
- Fix maximized window jitter on Windows.
- Correct notifications moving off screen on Windows.
- Address missing notifications in bots with topics.
- Fix exports of migrated groups missing old history.
- Resolve code blocks losing first line indentation.


* Thu Oct 22 2026 Danila Vershinin <info@getpagespeed.com> - 7.3.3-1
- Display TON DNS gift owners as clickable links.
- Resolve green video tint issue with D3D9 on Windows.
- Fix unusable media viewer transparency with ANGLE on Windows.
- Correct '?' typing issue showing Shortcuts legend.
- Ensure text rendering adheres to system settings on Windows.
- Address Chinese character display on older Windows versions.
- Fix potential crash during context loss on Windows.


* Wed Oct 21 2026 Danila Vershinin <info@getpagespeed.com> - 7.3.2-1
- Added support for replying to rich messages.
- Users can now move gifts to their Money card.
- Money card customization with unique gifts introduced.
- New QR code design for public usernames.
- Migrated to Qt 6 for improved Windows compatibility.


* Sun Oct 11 2026 Danila Vershinin <info@getpagespeed.com> - 7.3.1-1
- Fix wallet encryption failure with Windows Hello.
- Resolve issue with saving same passcode in wallet.
- Prevent copy-restricted media from reaching Downloads.
- Correct date color issues in custom themes.
- Remove Link attachment option in photo editor.


* Sat Oct 10 2026 Danila Vershinin <info@getpagespeed.com> - 7.3.0-1
- Introduced new money transfer feature.
- Enhanced user interface for financial transactions.
- Improved security for payment processing.
- Fixed bugs related to transaction history.
- Updated dependencies for better performance.
- Enhanced compatibility with latest operating systems.


* Fri Sep 18 2026 Danila Vershinin <info@getpagespeed.com> - 7.2.9-1
- upstream release v7.2.9


* Fri Sep 11 2026 Danila Vershinin <info@getpagespeed.com> - 7.2.8-1
- Fixed crashes caused by invalid Lottie files.
- Improved stability and performance of the application.


* Tue Sep 08 2026 Danila Vershinin <info@getpagespeed.com> - 7.2.7-1
- Fix crashes caused by invalid lottie files.
- Follow upstream rename of the Linux binary asset to td-setup-linux-x64.


* Sat Sep 05 2026 Danila Vershinin <info@getpagespeed.com> - 7.2.5-1
- Updated autoupdate manifest source for improved reliability.


* Thu Sep 03 2026 Danila Vershinin <info@getpagespeed.com> - 7.1.5-1
- Fix crash issue on Linux.
- Improved stability and performance.
- Updated dependencies for better compatibility.
- Minor UI enhancements for user experience.


* Fri Aug 28 2026 Danila Vershinin <info@getpagespeed.com> - 7.1.3-1
- upstream release v7.1.3


* Wed Aug 26 2026 Danila Vershinin <info@getpagespeed.com> - 7.1.2-1
- upstream release v7.1.2


* Sun Aug 23 2026 Danila Vershinin <info@getpagespeed.com> - 7.1.1-1
- upstream release v7.1.1


* Fri Aug 07 2026 Danila Vershinin <info@getpagespeed.com> - 7.0.9-1
- Added saving rich messages to HTML and importing them back.
- Introduced custom prompt tab for AI editing.
- Added experimental Vulkan rendering option for Linux users.
- Implemented various crash fixes.


* Sun Aug 02 2026 Danila Vershinin <info@getpagespeed.com> - 7.0.7-1
- Add geometric shapes to the image editor.
- Improve passkeys support across Windows, macOS, and Linux.
- Implement undo for moving and resizing items in the image editor.
- Extend pull gesture for unread forum topics in chats list.
- Fix Mini App cookies functionality on Linux.
- Address various crash issues.


* Tue Jul 28 2026 Danila Vershinin <info@getpagespeed.com> - 7.0.6-1
- Added option to mute profiles indefinitely with a left click.
- Enhanced rich message previews for tables, tasks, and titles.
- Resolved issues with adding admins in communities.
- Implemented various crash fixes.


* Fri Jul 24 2026 Danila Vershinin <info@getpagespeed.com> - 7.0.5-1
- Improved slideshow preload and animation in rich messages.
- Fixed empty space issue for stories in chat list.
- Adjusted custom emoji frame size in favorite reactions.
- Implemented various crash fixes.


* Wed Jul 22 2026 Danila Vershinin <info@getpagespeed.com> - 7.0.4-1
- Enable rich text editor for scheduled messages and quick replies.
- Upload rich message photos in high quality.
- Fix crash in some video file viewers.
- Fix crash in shared files section.


* Sat Jul 18 2026 Danila Vershinin <info@getpagespeed.com> - 7.0.2-1
- Fix editing of existing rich messages.
- Fix editing of scheduled rich messages.
- Enhance rich messages editor with drag-and-drop support.
- Improve table editing in rich messages.
- Allow forwarding to hidden community chats.


* Wed Jul 15 2026 Danila Vershinin <info@getpagespeed.com> - 7.0.1-1
- Introduced Rich Text Editor for enhanced message formatting.
- Added support for Telegram Communities for group management.
- Implemented Invisible Bot Messages feature for improved privacy.


* Sun Jun 14 2026 Danila Vershinin <info@getpagespeed.com> - 6.9.3-1
- Fix crash in formula parsing.
- Resolve field resize issues after Undo/Redo.
- Improve OpenGL support in Windows build.


* Sat Jun 13 2026 Danila Vershinin <info@getpagespeed.com> - 6.9.2-1
- Fix crash during OpenGL initialization on Linux.
- Resolve crash issues in calls on Windows ARM.
- Improve system proxy handling on Windows.
- Correct display of rich messages without text.
- Enhance rich message display in Recent Actions.
- Replace dispatch mechanism with TooManyCooks on Linux.


* Wed Jun 10 2026 Danila Vershinin <info@getpagespeed.com> - 6.9.1-1
- Fixed issue with sending multiple identical custom emojis.
- Resolved layout glitches in rich message display.


* Wed May 13 2026 Danila Vershinin <info@getpagespeed.com> - 6.8.2-1
- Fix sending existing custom reactions for non-premium users.
- Resolve sending reactions to non-member groups.
- Correct emoji pack viewing from search results.
- Improve portrait 4K video playback stability.
- Prevent lost captions on forwarded polls.
- Fix potential crashes in reaction reports.
- Restore 'Chatbots' feature for Telegram Business.


* Sat May 09 2026 Danila Vershinin <info@getpagespeed.com> - 6.8.1-1
- Fix crash when anonymous group admins send messages.
- Resolve issue with sending reactions in channels.


* Fri May 08 2026 Danila Vershinin <info@getpagespeed.com> - 6.8.0-1
- AI bots can now be tagged for answers in chats.
- New Chat Automation feature connects bots to user profiles.
- Custom AI styles available in text editor.
- Enhanced emoji and stickers search by keywords.
- Poll statistics now include charts and vote restrictions.
- Users can delete specific reactions in groups.
- Image editor improvements for brush size and text styles.


* Sat Apr 25 2026 Danila Vershinin <info@getpagespeed.com> - 6.7.8-1
- Added proxy auto-rotation option.
- Enabled seeking in video messages.
- Styled text items now support emojis.
- Introduced wheel zoom and panning in image editor.
- Manage and delete owned custom emoji packs.
- New submenus for adding foreign sticker and emoji packs.
- Improved reply header with file preview.


* Thu Apr 16 2026 Danila Vershinin <info@getpagespeed.com> - 6.7.6-1
- Added gradient-reveal animation for message text.
- Enabled draw-to-reply from shared media.
- Introduced frame-by-frame stepping in media view.
- Fixed loading issues for stickers and emoji search.
- Custom emoji picker added for premium reactions.
- Search functionality improved in pinned messages.
- Recent search entries now visible in settings.


* Wed Apr 08 2026 Danila Vershinin <info@getpagespeed.com> - 6.7.5-1
- Added support for gradual appearance of bot reply messages.


* Sat Apr 04 2026 Danila Vershinin <info@getpagespeed.com> - 6.7.2-1
- Added system audio capture for desktop sharing on macOS.
- Split playback speeds for voice and audio.
- Introduced unread media dot for voice messages.
- Added 'x' button to AI Tools promo toast.
- Fixed long forward messages preview issue.
- Resolved custom emoji reaction search by category.
- Fixed double context menu in photo sending confirmation.


* Thu Apr 02 2026 Danila Vershinin <info@getpagespeed.com> - 6.7.1-1
- Fixed crash in emoji panel animation.


* Wed Mar 04 2026 Danila Vershinin <info@getpagespeed.com> - 6.6.2-1
- Fix media file editing functionality.
- Resolve admin rights issue in legacy groups for tag editing.
- Correct opening of emoji packs from custom emoji clicks.


* Tue Mar 03 2026 Danila Vershinin <info@getpagespeed.com> - 6.6.1-1
- Fix crash in legacy groups members list.
- Improve display of member tags in legacy groups.
- Fast reply button now appears instantly.
- Option to hide fast reply button added.


* Mon Mar 02 2026 Danila Vershinin <info@getpagespeed.com> - 6.6.0-1
- Added member tags in group chats.
- Disabled sharing feature in private chats.
- Introduced timestamps for polls.
- Enabled login with Telegram account.
- Improved time and date formatting.


* Tue Feb 10 2026 Danila Vershinin <info@getpagespeed.com> - 6.5.1-1
- Added drag-and-drop functionality for chats to folders.
- Fixed crash when adding Recommended folders.
- Resolved crash in gifts selection layer.
- Restored missing Login Email button in Settings.
- Improved tab focus for chat search with hashtags.


* Sun Feb 08 2026 Danila Vershinin <info@getpagespeed.com> - 6.5.0-1
- New feature: Leave Groups to a New Admin.
- Added Log In With Telegram option.
- Introduced Gift Crafting functionality.
- Colored buttons for bot interactions.
- Enhanced search functionality in Settings.


* Mon Jan 12 2026 Danila Vershinin <info@getpagespeed.com> - 6.4.2-1
- Fixed non-closing popup menu items.
- Resolved crash during profile section resizing.
- Corrected text glitches from render optimizations.


* Tue Jan 06 2026 Danila Vershinin <info@getpagespeed.com> - 6.4.1-1
- Fix context menu double activations.
- Improve text rendering in animating bubbles.


* Sun Jan 04 2026 Danila Vershinin <info@getpagespeed.com> - 6.4.0-1
- Added AI Summaries feature for channel posts.
- Improved performance and stability across the application.
- Fixed various bugs affecting user experience.
- Enhanced security measures for user data protection.
- Updated dependencies for better compatibility.
- Minor UI improvements for better usability.


* Wed Dec 17 2025 Danila Vershinin <info@getpagespeed.com> - 6.3.9-1
- Fix crash in audio playback speed menu.
- Fix crash when deleting forum or bot topics.


* Tue Dec 16 2025 Danila Vershinin <info@getpagespeed.com> - 6.3.8-1
- Fix crash issue on older Linux systems.


* Sun Dec 07 2025 Danila Vershinin <info@getpagespeed.com> - 6.3.6-1
- Fix crash in media viewer.
- Fix crash in experimental settings.


* Thu Nov 27 2025 Danila Vershinin <info@getpagespeed.com> - 6.3.4-1
- Show active auctions above chats list.
- Add star sending effects in live stories.
- Fix back button in group member profile view.
- Export separate topics message history.
- Export audio files saved to profile.
- Implement various crash fixes.


* Sat Nov 22 2025 Danila Vershinin <info@getpagespeed.com> - 6.3.3-1
- Improved functionality for gift auctions.
- Enhanced user experience in auction features.


* Fri Nov 21 2025 Danila Vershinin <info@getpagespeed.com> - 6.3.2-1
- Improved support for gift auctions.
- Reordered stories in My Profile albums.
- Fixed bugs in new profile cover design.
- Added Saved Music to data export.


* Tue Nov 18 2025 Danila Vershinin <info@getpagespeed.com> - 6.3.1-1
- Reordered saved music in My Profile.
- Fixed cover overlapping information in My Profile.
- Resolved issues opening stories from My Profile.
- Fixed media viewer breaking after Live Stories.
- Addressed several potential crashes.


* Sun Nov 16 2025 Danila Vershinin <info@getpagespeed.com> - 6.3.0-1
- Added support for Gift auctions.
- Introduced support for Live stories.
- Updated design for profile pages.


* Thu Oct 23 2025 Danila Vershinin <info@getpagespeed.com>
- upstream release v6.2.4


* Mon Oct 13 2025 Danila Vershinin <info@getpagespeed.com>
- upstream release v6.2.3


* Sat Oct 11 2025 Danila Vershinin <info@getpagespeed.com>
- upstream release v6.2.2


* Tue Oct 07 2025 Danila Vershinin <info@getpagespeed.com>
- upstream release v6.1.4


* Mon Sep 08 2025 Danila Vershinin <info@getpagespeed.com>
- upstream release v6.1.3


* Fri Sep 05 2025 Danila Vershinin <info@getpagespeed.com>
- upstream release v6.1.2


* Wed Sep 03 2025 Danila Vershinin <info@getpagespeed.com>
- upstream release v6.1.1


* Tue Sep 02 2025 Danila Vershinin <info@getpagespeed.com>
- upstream release v6.1.0


* Sun Aug 03 2025 Danila Vershinin <info@getpagespeed.com>
- upstream release v6.0.2


* Fri Aug 01 2025 Danila Vershinin <info@getpagespeed.com>
- upstream release v6.0.0


* Sat Jul 26 2025 Danila Vershinin <info@getpagespeed.com>
- upstream release v5.16.6


* Tue Jul 15 2025 Danila Vershinin <info@getpagespeed.com>
- upstream release v5.16.4


* Wed Jul 09 2025 Danila Vershinin <info@getpagespeed.com>
- upstream release v5.16.3


* Sat Jul 05 2025 Danila Vershinin <info@getpagespeed.com>
- upstream release v5.16.2


* Thu Jul 03 2025 Danila Vershinin <info@getpagespeed.com>
- upstream release v5.16.1


* Sat Jun 14 2025 Danila Vershinin <info@getpagespeed.com>
- upstream release v5.15.4


* Tue Jun 10 2025 Danila Vershinin <info@getpagespeed.com>
- upstream release v5.15.3


* Fri Jun 06 2025 Danila Vershinin <info@getpagespeed.com>
- upstream release v5.15.2


* Thu Jun 05 2025 Danila Vershinin <info@getpagespeed.com>
- upstream release v5.15.0


* Mon May 19 2025 Danila Vershinin <info@getpagespeed.com>
- upstream release v5.14.3


* Sat May 10 2025 Danila Vershinin <info@getpagespeed.com>
- upstream release v5.14.2


* Fri May 02 2025 Danila Vershinin <info@getpagespeed.com>
- upstream release v5.14.0


* Fri Mar 28 2025 Danila Vershinin <info@getpagespeed.com>
- upstream release v5.13.1


* Thu Mar 27 2025 Danila Vershinin <info@getpagespeed.com>
- upstream release v5.13.0


* Tue Mar 11 2025 Danila Vershinin <info@getpagespeed.com>
- upstream release v5.12.3


* Sun Mar 09 2025 Danila Vershinin <info@getpagespeed.com>
- upstream release v5.12.1


* Fri Feb 14 2025 Danila Vershinin <info@getpagespeed.com>
- upstream release v5.11.1


* Thu Jan 30 2025 Danila Vershinin <info@getpagespeed.com>
- upstream release v5.10.7


* Mon Jan 27 2025 Danila Vershinin <info@getpagespeed.com>
- upstream release v5.10.6


* Sat Jan 25 2025 Danila Vershinin <info@getpagespeed.com>
- upstream release v5.10.5


* Thu Jan 23 2025 Danila Vershinin <info@getpagespeed.com>
- upstream release v5.10.4


* Sat Jan 11 2025 Danila Vershinin <info@getpagespeed.com>
- upstream release v5.10.3


* Thu Jan 09 2025 Danila Vershinin <info@getpagespeed.com>
- upstream release v5.10.2


* Wed Jan 08 2025 Danila Vershinin <info@getpagespeed.com>
- upstream release v5.10.1


* Fri Jan 03 2025 Danila Vershinin <info@getpagespeed.com>
- upstream release v5.10.0


* Thu Dec 05 2024 Danila Vershinin <info@getpagespeed.com>
- upstream release v5.9.0


* Sun Nov 24 2024 Danila Vershinin <info@getpagespeed.com>
- upstream release v5.8.3


* Wed Nov 20 2024 Danila Vershinin <info@getpagespeed.com>
- upstream release v5.8.2


* Mon Nov 18 2024 Danila Vershinin <info@getpagespeed.com>
- upstream release v5.8.1


* Wed Nov 06 2024 Danila Vershinin <info@getpagespeed.com>
- upstream release v5.7.2


* Sat Nov 02 2024 Danila Vershinin <info@getpagespeed.com>
- upstream release v5.7.1


* Fri Nov 01 2024 Danila Vershinin <info@getpagespeed.com>
- upstream release v5.7.0


* Wed Oct 16 2024 Danila Vershinin <info@getpagespeed.com>
- upstream release v5.6.3


* Tue Oct 15 2024 Danila Vershinin <info@getpagespeed.com>
- upstream release v5.6.2


* Tue Oct 08 2024 Danila Vershinin <info@getpagespeed.com>
- upstream release v5.6.1


* Sun Oct 06 2024 Danila Vershinin <info@getpagespeed.com>
- upstream release v5.6.0


* Sat Sep 14 2024 Danila Vershinin <info@getpagespeed.com>
- upstream release v5.5.5


* Fri Sep 13 2024 Danila Vershinin <info@getpagespeed.com>
- upstream release v5.5.4


* Wed Sep 11 2024 Danila Vershinin <info@getpagespeed.com>
- upstream release v5.5.3


* Tue Sep 10 2024 Danila Vershinin <info@getpagespeed.com>
- upstream release v5.5.2


* Sat Sep 07 2024 Danila Vershinin <info@getpagespeed.com>
- upstream release v5.5.1


* Tue Aug 20 2024 Danila Vershinin <info@getpagespeed.com>
- upstream release v5.4.1


* Thu Aug 15 2024 Danila Vershinin <info@getpagespeed.com>
- upstream release v5.4.0


* Sat Aug 03 2024 Danila Vershinin <info@getpagespeed.com>
- upstream release v5.3.2


* Fri Aug 02 2024 Danila Vershinin <info@getpagespeed.com>
- upstream release v5.3.1


* Mon Jul 08 2024 Danila Vershinin <info@getpagespeed.com>
- upstream release v5.2.3


* Wed Jul 03 2024 Danila Vershinin <info@getpagespeed.com>
- upstream release v5.2.2


* Tue Jul 02 2024 Danila Vershinin <info@getpagespeed.com>
- upstream release v5.2.1


* Mon Jul 01 2024 Danila Vershinin <info@getpagespeed.com>
- upstream release v5.2.0


* Sat Jun 15 2024 Danila Vershinin <info@getpagespeed.com>
- upstream release v5.1.7


* Fri Jun 07 2024 Danila Vershinin <info@getpagespeed.com>
- upstream release v5.1.4


* Tue Jun 04 2024 Danila Vershinin <info@getpagespeed.com>
- upstream release v5.1.2


* Sun Jun 02 2024 Danila Vershinin <info@getpagespeed.com>
- upstream release v5.1.1


* Sat Jun 01 2024 Danila Vershinin <info@getpagespeed.com>
- upstream release v5.1.0


* Wed May 29 2024 Danila Vershinin <info@getpagespeed.com>
- upstream release v5.0.4


* Sat May 25 2024 Danila Vershinin <info@getpagespeed.com>
- upstream release v5.0.2


* Sun May 05 2024 Danila Vershinin <info@getpagespeed.com>
- upstream release v5.0.1


* Fri May 03 2024 Danila Vershinin <info@getpagespeed.com> 5.0.0-1
- release 5.0.0

* Wed Apr 17 2024 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.16.8


* Tue Apr 16 2024 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.16.7


* Wed Apr 10 2024 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.16.6


* Mon Apr 08 2024 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.16.4


* Fri Apr 05 2024 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.16.2


* Wed Apr 03 2024 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.16.1


* Tue Apr 02 2024 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.16.0


* Thu Mar 14 2024 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.15.2


* Sat Mar 09 2024 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.15.1


* Mon Feb 19 2024 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.15.0


* Sun Feb 11 2024 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.14.15


* Sat Feb 10 2024 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.14.14


* Tue Feb 06 2024 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.14.13


* Fri Feb 02 2024 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.14.12


* Sat Jan 20 2024 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.14.9


* Fri Jan 19 2024 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.14.8


* Wed Jan 17 2024 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.14.6


* Wed Jan 10 2024 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.14.4


* Fri Jan 05 2024 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.14.3


* Wed Jan 03 2024 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.14.2


* Tue Jan 02 2024 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.14.1


* Mon Jan 01 2024 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.14.0


* Tue Dec 26 2023 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.13.1


* Sat Dec 02 2023 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.12.2


* Wed Nov 15 2023 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.11.8


* Tue Nov 14 2023 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.11.7


* Fri Nov 10 2023 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.11.6


* Tue Nov 07 2023 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.11.5


* Fri Nov 03 2023 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.11.3


* Thu Nov 02 2023 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.11.2


* Mon Oct 30 2023 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.11.1


* Sun Oct 29 2023 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.11.0


* Tue Oct 03 2023 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.10.3


* Sat Sep 30 2023 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.10.2


* Sun Sep 24 2023 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.10.1


* Sat Sep 23 2023 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.10.0


* Wed Sep 20 2023 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.9.9


* Sun Sep 17 2023 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.9.8


* Thu Sep 14 2023 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.9.7


* Wed Sep 06 2023 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.9.5


* Fri Sep 01 2023 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.9.4


* Wed Aug 23 2023 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.9.3


* Wed Aug 16 2023 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.9.1


* Tue Aug 15 2023 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.9.0


* Sun Jul 30 2023 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.8.10


* Thu Jul 27 2023 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.8.9


* Wed Jul 26 2023 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.8.8


* Sat Jul 22 2023 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.8.7


* Fri Jul 21 2023 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.8.5


* Thu Jun 15 2023 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.8.4


* Sat Jun 03 2023 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.8.3


* Tue Apr 25 2023 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.8.1


* Sun Apr 23 2023 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.8.0


* Wed Mar 22 2023 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.7.1


* Mon Mar 20 2023 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.7.0


* Sun Feb 26 2023 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.6.5


* Fri Feb 17 2023 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.6.3


* Fri Feb 10 2023 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.6.2


* Tue Feb 07 2023 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.6.1


* Sat Feb 04 2023 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.6.0


* Sun Jan 08 2023 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.5.3


* Wed Jan 04 2023 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.5.2


* Tue Jan 03 2023 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.5.1


* Sat Dec 31 2022 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.5.0


* Thu Dec 08 2022 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.4.1


* Wed Dec 07 2022 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.4.0


* Sat Nov 26 2022 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.3.4


* Tue Nov 08 2022 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.3.1


* Sun Nov 06 2022 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.3.0


* Sat Oct 01 2022 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.2.4


* Fri Sep 30 2022 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.2.3


* Sat Sep 17 2022 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.2.0


* Wed Aug 17 2022 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.1.1


* Sat Aug 13 2022 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.1.0


* Sun Jun 26 2022 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.0.2


* Sat Jun 25 2022 Danila Vershinin <info@getpagespeed.com>
- upstream release v4.0.1


* Wed Jun 22 2022 Danila Vershinin <info@getpagespeed.com> 4.0.0-1
- release 4.0.0

* Wed Apr 27 2022 Danila Vershinin <info@getpagespeed.com>
- upstream release v3.7.3


* Tue Apr 26 2022 Danila Vershinin <info@getpagespeed.com>
- upstream release v3.7.2


* Thu Apr 21 2022 Danila Vershinin <info@getpagespeed.com>
- upstream release v3.7.1


* Mon Apr 18 2022 Danila Vershinin <info@getpagespeed.com>
- upstream release v3.7.0


* Thu Mar 17 2022 Danila Vershinin <info@getpagespeed.com>
- upstream release v3.6.1


* Sat Mar 12 2022 Danila Vershinin <info@getpagespeed.com>
- upstream release v3.6.0


* Wed Feb 09 2022 Danila Vershinin <info@getpagespeed.com>
- upstream release v3.5.2


* Sat Feb 05 2022 Danila Vershinin <info@getpagespeed.com>
- upstream release v3.5.1


* Tue Feb 01 2022 Danila Vershinin <info@getpagespeed.com>
- upstream release v3.5.0


* Thu Jan 20 2022 Danila Vershinin <info@getpagespeed.com>
- upstream release v3.4.8


* Tue Jan 04 2022 Danila Vershinin <info@getpagespeed.com>
- upstream release v3.4.3


* Sat Jan 01 2022 Danila Vershinin <info@getpagespeed.com>
- upstream release v3.4.2


* Fri Dec 31 2021 Danila Vershinin <info@getpagespeed.com>
- upstream release v3.4.0


* Thu Dec 09 2021 Danila Vershinin <info@getpagespeed.com>
- upstream release v3.3.0


* Wed Nov 17 2021 Danila Vershinin <info@getpagespeed.com>
- upstream release v3.2.5


* Sun Nov 14 2021 Danila Vershinin <info@getpagespeed.com>
- upstream release v3.2.4


* Wed Nov 10 2021 Danila Vershinin <info@getpagespeed.com>
- upstream release v3.2.3


* Sat Nov 06 2021 Danila Vershinin <info@getpagespeed.com>
- upstream release v3.2.2


* Thu Nov 04 2021 Danila Vershinin <info@getpagespeed.com>
- upstream release v3.2.1


* Sat Oct 30 2021 Danila Vershinin <info@getpagespeed.com>
- upstream release v3.1.11


* Sat Oct 09 2021 Danila Vershinin <info@getpagespeed.com>
- upstream release v3.1.9


* Sun Sep 26 2021 Danila Vershinin <info@getpagespeed.com>
- upstream release v3.1.1


* Mon Sep 20 2021 Danila Vershinin <info@getpagespeed.com>
- upstream release v3.1.0


* Thu Sep 02 2021 Danila Vershinin <info@getpagespeed.com>
- upstream release v3.0.1


* Wed Sep 01 2021 Danila Vershinin <info@getpagespeed.com> 3.0.0-1
- release 3.0.0

* Thu Aug 12 2021 Danila Vershinin <info@getpagespeed.com>
- upstream release v2.9.3


* Sat Jul 31 2021 Danila Vershinin <info@getpagespeed.com>
- upstream release v2.9.0


* Mon Jul 19 2021 Danila Vershinin <info@getpagespeed.com>
- upstream release v2.8.11


* Fri Jul 16 2021 Danila Vershinin <info@getpagespeed.com>
- upstream release v2.8.10


* Fri Jul 16 2021 Danila Vershinin <info@getpagespeed.com>
- upstream release v2.8.10

* Fri Jul 16 2021 Danila Vershinin <info@getpagespeed.com> 2.8.8-1
- release 2.8.8

* Fri Jul 02 2021 Danila Vershinin <info@getpagespeed.com> 2.8.4-1
- release 2.8.4

* Tue Jun 29 2021 Danila Vershinin <info@getpagespeed.com> 2.8.3-1
- release 2.8.3

* Sun Jun 27 2021 Danila Vershinin <info@getpagespeed.com> 2.8.1-1
- release 2.8.1

* Thu Apr 29 2021 Danila Vershinin <info@getpagespeed.com> 2.7.4-1
- release 2.7.4

* Wed Apr 28 2021 Danila Vershinin <info@getpagespeed.com> 2.7.3-1
- release 2.7.3

* Tue Apr 27 2021 Danila Vershinin <info@getpagespeed.com> 2.7.2-1
- release 2.7.2

* Sun Mar 21 2021 Danila Vershinin <info@getpagespeed.com> 2.7.1-1
- release 2.7.1

* Sat Mar 20 2021 Danila Vershinin <info@getpagespeed.com> 2.7.0-1
- release 2.7.0

* Thu Feb 25 2021 Danila Vershinin <info@getpagespeed.com> 2.6.1-1
- release 2.6.1

* Wed Feb 24 2021 Danila Vershinin <info@getpagespeed.com> 2.6.0-1
- release 2.6.0

* Thu Feb 18 2021 Danila Vershinin <info@getpagespeed.com> 2.5.9-1
- release 2.5.9

* Sat Jan 30 2021 Danila Vershinin <info@getpagespeed.com> 2.5.8-1
- release 2.5.8

* Fri Jan 29 2021 Danila Vershinin <info@getpagespeed.com> 2.5.7-1
- release 2.5.7

* Thu Dec 24 2020 Danila Vershinin <info@getpagespeed.com> 2.5.1-1
- release 2.5.1

* Fri Nov 06 2020 Danila Vershinin <info@getpagespeed.com> 2.4.7-1
- release 2.4.7

* Tue Nov 03 2020 Danila Vershinin <info@getpagespeed.com> 2.4.6-1
- release 2.4.6

* Sat Oct 31 2020 Danila Vershinin <info@getpagespeed.com> 2.4.5-1
- release 2.4.5

* Sat Oct 24 2020 Danila Vershinin <info@getpagespeed.com> 2.4.4-1
- release 2.4.4

* Thu Oct 08 2020 Danila Vershinin <info@getpagespeed.com> 2.4.3-1
- release 2.4.3

* Sat Oct 03 2020 Danila Vershinin <info@getpagespeed.com> 2.4.2-1
- release 2.4.2

* Thu Oct 01 2020 Danila Vershinin <info@getpagespeed.com> 2.4.0-1
- release 2.4.0

* Mon Aug 24 2020 Danila Vershinin <info@getpagespeed.com> 2.3.2-1
- release 2.3.2

* Sun Aug 23 2020 Danila Vershinin <info@getpagespeed.com> 2.3.1-1
- release 2.3.1

* Sat Aug 15 2020 Danila Vershinin <info@getpagespeed.com> 2.3.0-1
- release 2.3.0

* Mon Jul 27 2020 Danila Vershinin <info@getpagespeed.com> 2.2.0-1
- release 2.2.0

* Thu Jun 25 2020 Danila Vershinin <info@getpagespeed.com> 2.1.13-1
- release 2.1.13

* Fri Jun 19 2020 Danila Vershinin <info@getpagespeed.com> 2.1.12-1
- release 2.1.12

* Tue Jun 09 2020 Danila Vershinin <info@getpagespeed.com> 2.1.11-1
- release 2.1.11

* Sat Jun 06 2020 Danila Vershinin <info@getpagespeed.com> 2.1.10-1
- release 2.1.10

* Mon May 25 2020 Danila Vershinin <info@getpagespeed.com> 2.1.7-1
- release 2.1.7

* Fri May 15 2020 Danila Vershinin <info@getpagespeed.com> 2.1.6-1
- release 2.1.6

* Thu May 14 2020 Danila Vershinin <info@getpagespeed.com> 2.1.5-1
- release 2.1.5

* Sun May 10 2020 Danila Vershinin <info@getpagespeed.com> 2.1.4-1
- release 2.1.4

* Sat May 09 2020 Danila Vershinin <info@getpagespeed.com> 2.1.3-1
- release 2.1.3

* Wed May 06 2020 Danila Vershinin <info@getpagespeed.com> 2.1.2-1
- release 2.1.2

* Sat May 02 2020 Danila Vershinin <info@getpagespeed.com> 2.1.1-1
- release 2.1.1

* Fri Apr 24 2020 Danila Vershinin <info@getpagespeed.com> 2.1.0-1
- release 2.1.0

* Wed Apr 01 2020 Danila Vershinin <info@getpagespeed.com> 2.0.1-1
- upstream version auto-updated to 2.0.1

* Tue Mar 31 2020 Danila Vershinin <info@getpagespeed.com> 2.0.0-1
- upstream version auto-updated to 2.0.0

* Wed Mar 18 2020 Danila Vershinin <info@getpagespeed.com> 1.9.21-1
- upstream version auto-updated to 1.9.21

* Wed Feb 19 2020 Danila Vershinin <info@getpagespeed.com> 1.9.14-1
- upstream version auto-updated to 1.9.14

* Tue Jan 28 2020 Danila Vershinin <info@getpagespeed.com> 1.9.9-1
- upstream version auto-updated to 1.9.9

* Wed Jan 22 2020 Danila Vershinin <info@getpagespeed.com> 1.9.6-1
- upstream version auto-updated to 1.9.6

* Sun Jan 19 2020 Danila Vershinin <info@getpagespeed.com> 1.9.4-1
- upstream version auto-updated to 1.9.4

* Wed Jan 01 2020 Danila Vershinin <info@getpagespeed.com> 1.9.3-1
- upstream version auto-updated to 1.9.3

* Thu Oct 10 2019 Danila Vershinin <info@getpagespeed.com> 1.8.15-1
- upstream version auto-updated to 1.8.15

* Tue Oct 08 2019 Danila Vershinin <info@getpagespeed.com> 1.8.15-1
- upstream version auto-updated to 1.8.15

* Fri Sep 06 2019 Danila Vershinin <info@getpagespeed.com> 1.8.3-1
- upstream version auto-updated to 1.8.3

* Wed Aug 21 2019 Danila Vershinin <info@getpagespeed.com> 1.8.2-1
- upstream version auto-updated to 1.8.2

* Sat Aug 10 2019 Danila Vershinin <info@getpagespeed.com> 1.8.1-1
- upstream version auto-updated to 1.8.1

* Thu Aug 01 2019 Danila Vershinin <info@getpagespeed.com> 1.7.15-1
- upstream version auto-updated to 1.7.15

* Sat Jul 20 2019 Danila Vershinin <info@getpagespeed.com> 1.7.14-1
- upstream version auto-updated to 1.7.14

* Sat Jul 20 2019 Danila Vershinin <info@getpagespeed.com> 1.7.15-1
- upstream version auto-updated to 1.7.15

* Mon Jul 08 2019 Danila Vershinin <info@getpagespeed.com> 1.7.14-1
- upstream version auto-updated to 1.7.14

* Sun Jul 07 2019 Danila Vershinin <info@getpagespeed.com> 1.7.13-1
- upstream version auto-updated to 1.7.13

* Sat Jul 06 2019 Danila Vershinin <info@getpagespeed.com> 1.7.11-1
- upstream version auto-updated to 1.7.11

* Thu Jun 27 2019 Danila Vershinin <info@getpagespeed.com> 1.7.10-2
- correct build architecture

* Tue Jun 25 2019 Danila Vershinin <info@getpagespeed.com> 1.7.10-1
- upstream version auto-updated to 1.7.10

* Sat Apr 13 2019 Danila Vershinin <info@getpagespeed.com> 1.6.7-1
- update to 1.6.7

* Wed Sep 14 2016 rkady L. Shane <ashejn@russianfedora.pro> 0.10.6-1
- update to 0.10.6

* Mon Aug  8 2016 rkady L. Shane <ashejn@russianfedora.pro> 0.10.1-2
- added appdata file

* Mon Aug  8 2016 rkady L. Shane <ashejn@russianfedora.pro> 0.10.1-1
- update to 0.10.1

* Thu Aug  4 2016 rkady L. Shane <ashejn@russianfedora.pro> 0.10.0-1
- update to 0.10.0

* Mon Jun 27 2016 Arkady L. Shane <ashejn@russianfedora.pro> - 0.9.56-1.R
- update to 0.9.56

* Thu Jun 16 2016 Arkady L. Shane <ashejn@russianfedora.pro> - 0.9.51-1.R
- update to 0.9.51

* Wed May 25 2016 Arkady L. Shane <ashejn@russianfedora.pro> - 0.9.49-1.R
- update to 0.9.49

* Wed May 11 2016 Arkady L. Shane <ashejn@russianfedora.pro> - 0.9.48-1.R
- update to 0.9.48

* Thu Apr 14 2016 Arkady L. Shane <ashejn@russianfedora.pro> - 0.9.42-1.R
- update to 0.9.42

* Wed Apr 13 2016 Arkady L. Shane <ashejn@russianfedora.pro> - 0.9.41-1.R
- update to 0.9.41

* Tue Apr  5 2016 Arkady L. Shane <ashejn@russianfedora.pro> - 0.9.40-1.R
- update to 0.9.40

* Wed Mar 16 2016 Arkady L. Shane <ashejn@russianfedora.pro> - 0.9.33-1.R
- update to 0.9.33

* Tue Mar 15 2016 Arkady L. Shane <ashejn@russianfedora.pro> - 0.9.32-1.R
- update to 0.9.32

* Mon Feb 29 2016 Arkady L. Shane <ashejn@russianfedora.pro> - 0.9.28-1.R
- update to 0.9.28

* Tue Feb 23 2016 Arkady L. Shane <ashejn@russianfedora.pro> - 0.9.26-1.R
- update to 0.9.26

* Wed Feb 17 2016 Arkady L. Shane <ashejn@russianfedora.pro> - 0.9.24-1.R
- update to 0.9.18

* Sun Jan 10 2016 Arkady L. Shane <ashejn@russianfedora.pro> - 0.9.18-1.R
- update to 0.9.18

* Thu Dec 10 2015 Arkady L. Shane <ashejn@russianfedora.pro> - 0.9.15-1.R
- update to 0.9.15

* Thu Nov 26 2015 Arkady L. Shane <ashejn@russianfedora.pro> - 0.9.13-1.R
- update to 0.9.13

* Fri Nov 13 2015 Arkady L. Shane <ashejn@russianfedora.pro> - 0.9.10-1.R
- update to 0.9.10

* Tue Oct 27 2015 Arkady L. Shane <ashejn@russianfedora.pro> - 0.9.6-1.R
- clean up spec
- update to 0.9.6

* Mon Aug 03 2015 rommon <rommon@t-online.de> - 0.8.45-1
- update to new version

* Sat Jul 18 2015 rommon <rommon@t-online.de> - 0.8.38-1
- update to new version

* Fri Jun 26 2015 rommon <rommon@t-online.de> - 0.8.32-1
- update to new version
- rename from telegram to telegram-desktop

* Tue Jun 9 2015 rommon <rommon@t-online.de> - 0.8.24-1
- update to new version

* Fri May 1 2015 rommon <rommon@t-online.de> - 0.8.11-1
- update to new version

* Mon Apr 27 2015 rommon <rommon@t-online.de> - 0.8.7-1
- update to new version

* Mon Apr 27 2015 rommon <rommon@t-online.de> - 0.8.4-5
- fix icon permissions

* Fri Apr 24 2015 rommon <rommon@t-online.de> - 0.8.4-4
- fix desktop file

* Tue Apr 21 2015 rommon <rommon@t-online.de> - 0.8.4-3
- changed desktop file

* Tue Apr 21 2015 rommon <rommon@t-online.de> - 0.8.4-2
- adaption for 32/64 bit builds

* Tue Apr 21 2015 rommon <rommon@t-online.de> - 0.8.4-1
- initial package