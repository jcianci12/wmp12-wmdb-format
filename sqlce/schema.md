# WMP12 .wmdb schema (SQL Server Compact 4.0)

Dumped from `CurrentDatabase_400.wmdb` with the SQL Server Compact 4.0 ADO.NET provider
(`INFORMATION_SCHEMA.TABLES`, `INFORMATION_SCHEMA.COLUMNS`, `INFORMATION_SCHEMA.INDEXES`).

Tables: **15**, columns: **508**.

| Table | Columns | Rows |
|---|---|---|
| DeletedFilesCore | 6 | 51 |
| DeviceCore | 50 | 2 |
| DeviceMediaCore | 26 | 0 |
| DeviceShareCore | 8 | 0 |
| MetadataRequestCore | 12 | 33 |
| MusicCore | 67 | 6903 |
| MusicExtended | 52 | 6903 |
| OtherCore | 43 | 0 |
| PhotoCore | 37 | 231 |
| PhotoExtended | 9 | 231 |
| PlaylistCore | 67 | 13 |
| RadioCore | 23 | 0 |
| UserCore | 14 | 1 |
| VideoCore | 58 | 9 |
| VideoExtended | 36 | 9 |

## DeletedFilesCore (51 rows)

| # | Column | Type | Max length | Nullable |
|---|---|---|---|---|
| 1 | DeletedFiles.Key | ulong |  | NO |
| 2 | DeletedFiles.FileUrlExText | ntext | 536870911 | YES |
| 3 | DeletedFiles.FileUrlExBit | bit |  | YES |
| 4 | DeletedFiles.FileUrl | nvarchar | 4000 | YES |
| 5 | DeletedFiles.TrackingID | uniqueidentifier |  | YES |
| 6 | DeletedFiles.Type | ulong |  | YES |

Indexes: DeletedFiles.FileUrl (UNIQUE: DeletedFiles.FileUrl); DeletedFiles.Key (UNIQUE: DeletedFiles.Key); DeletedFiles.Type (UNIQUE: DeletedFiles.Type, DeletedFiles.Key)

## DeviceCore (2 rows)

| # | Column | Type | Max length | Nullable |
|---|---|---|---|---|
| 1 | Device.Key | ulong |  | NO |
| 2 | Device.ModifiedTime | datetime |  | YES |
| 3 | Device.AcquiredContentRetrievalTransactionID | ulong |  | YES |
| 4 | Device.PercentSpaceReserved | ulong |  | YES |
| 5 | Device.LastConnectTime | datetime |  | YES |
| 6 | Device.Protocol | uniqueidentifier |  | YES |
| 7 | Device.Version | ulong |  | YES |
| 8 | Device.SyncTriggerEventIndex | ulong |  | YES |
| 9 | Device.TranscodeTriggerEventIndex | ulong |  | YES |
| 10 | Device.DesiresAudio | bit |  | YES |
| 11 | Device.DesiresVideo | bit |  | YES |
| 12 | Device.DesiresPhoto | bit |  | YES |
| 13 | Device.FriendlyNameGenerated | bit |  | YES |
| 14 | Device.CanSync | bit |  | YES |
| 15 | Device.GuestPrompt | bit |  | YES |
| 16 | Device.Capabilities | ntext | 536870911 | YES |
| 17 | Device.PreferredAudioBitrate | ulong |  | YES |
| 18 | Device.PreferredVideoBitrate | ulong |  | YES |
| 19 | Device.RelationshipID | nvarchar | 4000 | YES |
| 20 | Device.SyncOnConnect | bit |  | YES |
| 21 | Device.SerialNumber | nvarchar | 4000 | YES |
| 22 | Device.Name | nvarchar | 4000 | YES |
| 23 | Device.SyncRelationship | ulong |  | YES |
| 24 | Device.SyncIndex | ulong |  | YES |
| 25 | Device.SyncShuffle | bit |  | YES |
| 26 | Device.TotalSpace | ubigint |  | YES |
| 27 | Device.FreeSpace | ubigint |  | YES |
| 28 | Device.Connected | bit |  | YES |
| 29 | Device.SyncItemCount | ulong |  | YES |
| 30 | Device.SyncPercentComplete | ulong |  | YES |
| 31 | Device.LastSyncTime | datetime |  | YES |
| 32 | Device.FriendlyName | nvarchar | 4000 | YES |
| 33 | Device.LastSyncErrorCount | ulong |  | YES |
| 34 | Device.LastSyncNoFitCount | ulong |  | YES |
| 35 | Device.SyncToRoot | bit |  | YES |
| 36 | Device.TranscodingEnabled | bit |  | YES |
| 37 | Device.LastSyncKey | ulong |  | YES |
| 38 | Device.SupportsAudio | bit |  | YES |
| 39 | Device.SupportsVideo | bit |  | YES |
| 40 | Device.SupportsPhoto | bit |  | YES |
| 41 | Device.PendingActions | ntext | 536870911 | YES |
| 42 | Device.FreeSpaceLastSync | ubigint |  | YES |
| 43 | Device.DeviceSyncSupportFlags | ulong |  | YES |
| 44 | Device.ResyncAudio | bit |  | YES |
| 45 | Device.ResyncVideo | bit |  | YES |
| 46 | Device.DeviceID | nvarchar | 4000 | YES |
| 47 | Device.FirmwareVersion | nvarchar | 4000 | YES |
| 48 | Device.AutoSyncDefaultRules | bit |  | YES |
| 49 | Device.UpsellPrompt | bit |  | YES |
| 50 | Device.CheckDeviceMediaSize | bit |  | YES |

Indexes: Device.Key (UNIQUE: Device.Key); Device.SerialNumber (UNIQUE: Device.SerialNumber, Device.Key)

## DeviceMediaCore (0 rows)

| # | Column | Type | Max length | Nullable |
|---|---|---|---|---|
| 1 | DeviceMedia.Key | ulong |  | NO |
| 2 | DeviceMedia.ModifiedTime | datetime |  | YES |
| 3 | DeviceMedia.Type | ulong |  | YES |
| 4 | DeviceMedia.FileUrlExText | ntext | 536870911 | YES |
| 5 | DeviceMedia.FileUrlExBit | bit |  | YES |
| 6 | DeviceMedia.NameOnDevice | nvarchar | 4000 | YES |
| 7 | DeviceMedia.SizeOnDevice | ulong |  | YES |
| 8 | DeviceMedia.SyncIndex | ulong |  | YES |
| 9 | DeviceMedia.TrackingId | uniqueidentifier |  | YES |
| 10 | DeviceMedia.WasTranscoded | bit |  | YES |
| 11 | DeviceMedia.OnDevice | bit |  | YES |
| 12 | DeviceMedia.DateTranscoded | datetime |  | YES |
| 13 | DeviceMedia.TranscodedFilename | nvarchar | 4000 | YES |
| 14 | DeviceMedia.PlayCount | ulong |  | YES |
| 15 | DeviceMedia.UserRating | ulong |  | YES |
| 16 | DeviceMedia.UpdateTime | datetime |  | YES |
| 17 | DeviceMedia.NeedsResync | bit |  | YES |
| 18 | DeviceMedia.TrackTitle | nvarchar | 4000 | YES |
| 19 | DeviceMedia.AlbumTitle | nvarchar | 4000 | YES |
| 20 | DeviceMedia.AlbumArtist | nvarchar | 4000 | YES |
| 21 | DeviceMedia.TrackArtist | nvarchar | 4000 | YES |
| 22 | DeviceMedia.TrackNumber | ulong |  | YES |
| 23 | DeviceMedia.TrackGenre | nvarchar | 4000 | YES |
| 24 | DeviceMedia.TrackReleaseDate | datetime |  | YES |
| 25 | DeviceMedia.AlbumPUOID | nvarchar | 4000 | YES |
| 26 | DeviceMedia.MarkedForDeletion | bit |  | YES |

Indexes: DeviceMedia.DateTranscoded (UNIQUE: DeviceMedia.DateTranscoded, DeviceMedia.Key); DeviceMedia.Key (UNIQUE: DeviceMedia.Key); DeviceMedia.MarkedForDeletion (UNIQUE: DeviceMedia.MarkedForDeletion, DeviceMedia.Key); DeviceMedia.NameOnDevice (IDX: DeviceMedia.NameOnDevice); DeviceMedia.OnDevice (UNIQUE: DeviceMedia.OnDevice, DeviceMedia.Key); DeviceMedia.SyncIndex (UNIQUE: DeviceMedia.SyncIndex, DeviceMedia.Key); DeviceMedia.TrackingId (UNIQUE: DeviceMedia.TrackingId, DeviceMedia.Key); DeviceMedia.TrackReleaseDate (UNIQUE: DeviceMedia.TrackReleaseDate, DeviceMedia.Key); DeviceMedia.WasTranscoded (UNIQUE: DeviceMedia.WasTranscoded, DeviceMedia.Key)

## DeviceShareCore (0 rows)

| # | Column | Type | Max length | Nullable |
|---|---|---|---|---|
| 1 | DeviceShare.Key | ulong |  | NO |
| 2 | DeviceShare.ModifiedTime | datetime |  | YES |
| 3 | DeviceShare.DeviceID | nvarchar | 4000 | YES |
| 4 | DeviceParams.MultipleCount | ulong |  | YES |
| 5 | DeviceShare.DeviceParams.MediaType | nvarchar | 4000 | YES |
| 6 | DeviceShare.DeviceParams.ParentalRatings | nvarchar | 4000 | YES |
| 7 | DeviceShare.DeviceParams.StarRatings | nvarchar | 4000 | YES |
| 8 | DeviceShare.DeviceParams.ViewPrivate | nvarchar | 4000 | YES |

Indexes: DeviceShare.DeviceID (UNIQUE: DeviceShare.DeviceID, DeviceShare.Key); DeviceShare.Key (UNIQUE: DeviceShare.Key)

## MetadataRequestCore (33 rows)

| # | Column | Type | Max length | Nullable |
|---|---|---|---|---|
| 1 | MetadataRequest.Key | ulong |  | NO |
| 2 | MetadataRequest.TOCorDVDIDExText | ntext | 536870911 | YES |
| 3 | MetadataRequest.TOCorDVDIDExBit | bit |  | YES |
| 4 | MetadataRequest.TOCorDVDID | nvarchar | 4000 | YES |
| 5 | MetadataRequest.CollectionID | uniqueidentifier |  | YES |
| 6 | MetadataRequest.MDRDocument | ntext | 536870911 | YES |
| 7 | MetadataRequest.Locale | ulong |  | YES |
| 8 | MetadataRequest.Pending | bit |  | YES |
| 9 | MetadataRequest.Downloaded | bit |  | YES |
| 10 | MetadataRequest.ISCD | bit |  | YES |
| 11 | MetadataRequest.RequestID | nvarchar | 4000 | YES |
| 12 | MetadataRequest.Validated | bit |  | YES |

Indexes: MetadataRequest.CollectionID (UNIQUE: MetadataRequest.CollectionID, MetadataRequest.Key); MetadataRequest.Downloaded (UNIQUE: MetadataRequest.Downloaded, MetadataRequest.Key); MetadataRequest.ISCD (UNIQUE: MetadataRequest.ISCD, MetadataRequest.Key); MetadataRequest.Key (UNIQUE: MetadataRequest.Key); MetadataRequest.Locale (UNIQUE: MetadataRequest.Locale, MetadataRequest.Key); MetadataRequest.Pending (UNIQUE: MetadataRequest.Pending, MetadataRequest.Key); MetadataRequest.TOCorDVDID (IDX: MetadataRequest.TOCorDVDID); MetadataRequest.Validated (UNIQUE: MetadataRequest.Validated, MetadataRequest.Key); MetadataRequestUniqueID (UNIQUE: MetadataRequest.TOCorDVDID, MetadataRequest.CollectionID, MetadataRequest.Locale)

## MusicCore (6903 rows)

| # | Column | Type | Max length | Nullable |
|---|---|---|---|---|
| 1 | Track.Key | ulong |  | NO |
| 2 | Track.ModifiedTime | datetime |  | YES |
| 3 | Track.Title | nvarchar | 4000 | YES |
| 4 | Track.TrackNumber | ulong |  | YES |
| 5 | Track.SyncInfo | ulong |  | YES |
| 6 | Track.AudioFormat | uniqueidentifier |  | YES |
| 7 | Track.SyncState | ulong |  | YES |
| 8 | Track.SyncState2 | ulong |  | YES |
| 9 | Track.ReleaseTime | datetime |  | YES |
| 10 | Track.YearReleased | ulong |  | YES |
| 11 | Track.Duration | ulong |  | YES |
| 12 | Track.FileUrlExText | ntext | 536870911 | YES |
| 13 | Track.FileUrlExBit | bit |  | YES |
| 14 | Track.FileUrl | nvarchar | 4000 | YES |
| 15 | Track.FileSize | ubigint |  | YES |
| 16 | Track.Bitrate | ulong |  | YES |
| 17 | Track.MediaClassPrimaryId | uniqueidentifier |  | YES |
| 18 | Track.MediaClassSecondaryId | uniqueidentifier |  | YES |
| 19 | Track.WMContentId | uniqueidentifier |  | YES |
| 20 | Track.TrackingId | uniqueidentifier |  | YES |
| 21 | Track.FileType | nvarchar | 4000 | YES |
| 22 | Track.CanonicalFileType | nvarchar | 4000 | YES |
| 23 | Track.UpdateTime | ubigint |  | YES |
| 24 | Track.FileSyncTime | ubigint |  | YES |
| 25 | Track.DatabaseDirty | bit |  | YES |
| 26 | Track.SubscriptionContentID | nvarchar | 4000 | YES |
| 27 | Track.FakeSubscriptionContentID | bit |  | YES |
| 28 | Track.MetadataProviderRequestState | ulong |  | YES |
| 29 | Track.MetadataProviderRequestTime | datetime |  | YES |
| 30 | Track.PeakValue | ulong |  | YES |
| 31 | Track.AverageValue | ulong |  | YES |
| 32 | Track.FakeTitle | bit |  | YES |
| 33 | Track.FakeContentDistributor | bit |  | YES |
| 34 | Track.MetadataNeedsWork | ulong |  | YES |
| 35 | Track.Mood | nvarchar | 4000 | YES |
| 36 | Composer.MultipleCount | ulong |  | YES |
| 37 | Composer.Name | nvarchar | 4000 | YES |
| 38 | Genre.MultipleCount | ulong |  | YES |
| 39 | Genre.Name | nvarchar | 4000 | YES |
| 40 | Artist.MultipleCount | ulong |  | YES |
| 41 | Artist.Name | nvarchar | 4000 | YES |
| 42 | Album.Title | nvarchar | 4000 | YES |
| 43 | Album.AlbumArtist | nvarchar | 4000 | YES |
| 44 | Album.WMCollectionId | uniqueidentifier |  | YES |
| 45 | Album.AlbumId | nvarchar | 4000 | YES |
| 46 | DisplayArtist.Name | nvarchar | 4000 | YES |
| 47 | User.LastPlayedTime | datetime |  | YES |
| 48 | User.Rating | ulong |  | YES |
| 49 | User.EffectiveRating | ulong |  | YES |
| 50 | User.ServiceRating | ulong |  | YES |
| 51 | User.Playcount.Total | ulong |  | YES |
| 52 | User.Playcount.Morning | ulong |  | YES |
| 53 | User.Playcount.Afternoon | ulong |  | YES |
| 54 | User.Playcount.Evening | ulong |  | YES |
| 55 | User.Playcount.Night | ulong |  | YES |
| 56 | User.Playcount.Weekday | ulong |  | YES |
| 57 | User.Playcount.Weekend | ulong |  | YES |
| 58 | User.Custom1 | ntext | 536870911 | YES |
| 59 | User.Custom2 | ntext | 536870911 | YES |
| 60 | User.EffectiveRatingComputed | datetime |  | YES |
| 61 | Track.ResultSortOrder1 | nvarchar | 4000 | YES |
| 62 | Track.ResultSortOrder2 | nvarchar | 4000 | YES |
| 63 | Track.ResultSortOrder3 | nvarchar | 4000 | YES |
| 64 | Track.ResultSortOrder4 | nvarchar | 4000 | YES |
| 65 | Track.DLNAProfileID | nvarchar | 4000 | YES |
| 66 | Track.SharingStatus | ulong |  | YES |
| 67 | Track.HasHMEACL | bit |  | YES |

Indexes: Album.AlbumId (UNIQUE: Album.AlbumId, Track.Key); Album.Title (UNIQUE: Album.Title, Track.Key); Album.WMCollectionId (UNIQUE: Album.WMCollectionId, Track.Key); Artist.Name (UNIQUE: Artist.Name, Artist.MultipleCount, Track.Key); Artist.NameMultIndex (UNIQUE: Artist.MultipleCount, Artist.Name, Track.Key); DisplayArtist.Name (UNIQUE: DisplayArtist.Name, Track.Key); Genre.Name (UNIQUE: Genre.Name, Genre.MultipleCount, Track.Key); Genre.NameMultIndex (UNIQUE: Genre.MultipleCount, Genre.Name, Track.Key); Track.DatabaseDirty (UNIQUE: Track.DatabaseDirty, Track.Key); Track.DLNAProfileID (UNIQUE: Track.DLNAProfileID, Track.Key); Track.FileSize (UNIQUE: Track.FileSize, Track.Key); Track.FileUrl (UNIQUE: Track.FileUrl); Track.HasHMEACL (UNIQUE: Track.HasHMEACL, Track.Key); Track.Key (UNIQUE: Track.Key, Track.FileSize, Track.Duration); Track.MediaClassSecondaryId (UNIQUE: Track.MediaClassSecondaryId, Track.Key); Track.MetadataNeedsWork (UNIQUE: Track.MetadataNeedsWork, Track.Key); Track.MetadataProviderRequestState (UNIQUE: Track.MetadataProviderRequestState, Track.Key); Track.MetadataProviderRequestTime (UNIQUE: Track.MetadataProviderRequestTime, Track.Key); Track.ResultSortOrder1 (UNIQUE: Track.ResultSortOrder1, Track.Key); Track.ResultSortOrder2 (UNIQUE: Track.ResultSortOrder2, Track.Key); Track.ResultSortOrder3 (UNIQUE: Track.ResultSortOrder3, Track.Key); Track.ResultSortOrder4 (UNIQUE: Track.ResultSortOrder4, Track.Key); Track.SharingStatus (UNIQUE: Track.SharingStatus, Track.Key); Track.SyncState (UNIQUE: Track.SyncState, Track.Key); Track.SyncState2 (UNIQUE: Track.SyncState2, Track.Key); Track.Title (UNIQUE: Track.Title, Track.Key); Track.TrackingId (UNIQUE: Track.TrackingId, Track.Key); User.EffectiveRatingComputed (UNIQUE: User.EffectiveRatingComputed, Track.Key); User.Playcount.Total (UNIQUE: User.Playcount.Total, Track.Key)

## MusicExtended (6903 rows)

| # | Column | Type | Max length | Nullable |
|---|---|---|---|---|
| 1 | Track.KeyEx | ulong |  | NO |
| 2 | Track.PerformingGroup | nvarchar | 4000 | YES |
| 3 | Track.RecordingTime | datetime |  | YES |
| 4 | Track.ContentGroupDescription | nvarchar | 4000 | YES |
| 5 | Track.SubTitle | nvarchar | 4000 | YES |
| 6 | Track.FileLinkTracking | image | 1073741823 | YES |
| 7 | Track.Protected | bit |  | YES |
| 8 | Track.ProtectionType | nvarchar | 4000 | YES |
| 9 | Track.EncodingTime | datetime |  | YES |
| 10 | Track.ParentalRating | nvarchar | 4000 | YES |
| 11 | Track.InitialKey | nvarchar | 4000 | YES |
| 12 | Track.Copyright | nvarchar | 4000 | YES |
| 13 | Track.AcquisitonTime | datetime |  | YES |
| 14 | Track.MediaType | nvarchar | 4000 | YES |
| 15 | Track.MetadataState | ulong |  | YES |
| 16 | Track.UniqueFileIdentifiers | ntext | 536870911 | YES |
| 17 | Track.Period | nvarchar | 4000 | YES |
| 18 | Track.ContentDistributor | nvarchar | 4000 | YES |
| 19 | Track.Lyrics | ntext | 536870911 | YES |
| 20 | Track.DRMKeyID | nvarchar | 4000 | YES |
| 21 | Track.DRMIndividualizedVersion | nvarchar | 4000 | YES |
| 22 | Track.LinkedFileURL | nvarchar | 4000 | YES |
| 23 | Track.ArtInFile | bit |  | YES |
| 24 | Track.ShadowFileSourceFileType | nvarchar | 4000 | YES |
| 25 | Track.ShadowFileSourceDRMType | nvarchar | 4000 | YES |
| 26 | Track.ContentDistributorDuration | ulong |  | YES |
| 27 | Writer.MultipleCount | ulong |  | YES |
| 28 | Track.Writer.Name | nvarchar | 4000 | YES |
| 29 | Conductor.MultipleCount | ulong |  | YES |
| 30 | Track.Conductor.Name | nvarchar | 4000 | YES |
| 31 | Language.MultipleCount | ulong |  | YES |
| 32 | Track.Language.Name | nvarchar | 4000 | YES |
| 33 | Publisher.MultipleCount | ulong |  | YES |
| 34 | Track.Publisher.Name | nvarchar | 4000 | YES |
| 35 | Album.TOCExText | ntext | 536870911 | YES |
| 36 | Album.TOCExBit | bit |  | YES |
| 37 | Album.TOC | nvarchar | 4000 | YES |
| 38 | Album.WMCollectionGroupId | uniqueidentifier |  | YES |
| 39 | Album.ProviderName | nvarchar | 4000 | YES |
| 40 | Album.ProviderRating | nvarchar | 4000 | YES |
| 41 | Album.ProviderStyle | nvarchar | 4000 | YES |
| 42 | Album.SmallArtUrl | ntext | 536870911 | YES |
| 43 | Album.LargeArtUrl | ntext | 536870911 | YES |
| 44 | Album.BuyUrl | ntext | 536870911 | YES |
| 45 | Album.BuyTicketParams | ntext | 536870911 | YES |
| 46 | Album.MoreInfoUrl | ntext | 536870911 | YES |
| 47 | Album.ProviderUrl | ntext | 536870911 | YES |
| 48 | Album.ProviderLogoUrl | ntext | 536870911 | YES |
| 49 | Album.PartOfSet | nvarchar | 4000 | YES |
| 50 | Album.IsCompilation | bit |  | YES |
| 51 | Category.MultipleCount | ulong |  | YES |
| 52 | Track.Category.Name | nvarchar | 4000 | YES |

Indexes: Album.TOC (IDX: Album.TOC); Track.ContentDistributor (UNIQUE: Track.ContentDistributor, Track.KeyEx); Track.KeyEx (UNIQUE: Track.KeyEx)

## OtherCore (0 rows)

| # | Column | Type | Max length | Nullable |
|---|---|---|---|---|
| 1 | Other.Key | ulong |  | NO |
| 2 | Other.ModifiedTime | datetime |  | YES |
| 3 | Other.Title | nvarchar | 4000 | YES |
| 4 | Other.Duration | ulong |  | YES |
| 5 | Other.FileUrlExText | ntext | 536870911 | YES |
| 6 | Other.FileUrlExBit | bit |  | YES |
| 7 | Other.FileUrl | nvarchar | 4000 | YES |
| 8 | Other.FileLinkTracking | image | 1073741823 | YES |
| 9 | Other.FileSize | ubigint |  | YES |
| 10 | Other.Bitrate | ulong |  | YES |
| 11 | Other.MediaClassPrimaryId | uniqueidentifier |  | YES |
| 12 | Other.MediaClassSecondaryId | uniqueidentifier |  | YES |
| 13 | Other.TrackingId | uniqueidentifier |  | YES |
| 14 | Other.AcquisitonTime | datetime |  | YES |
| 15 | Other.FileType | nvarchar | 4000 | YES |
| 16 | Other.CanonicalFileType | nvarchar | 4000 | YES |
| 17 | Other.MediaType | nvarchar | 4000 | YES |
| 18 | Other.UpdateTime | ubigint |  | YES |
| 19 | Other.FileSyncTime | ubigint |  | YES |
| 20 | Other.DatabaseDirty | bit |  | YES |
| 21 | Other.FakeTitle | bit |  | YES |
| 22 | Other.LinkedFileURL | nvarchar | 4000 | YES |
| 23 | Other.SyncState | ulong |  | YES |
| 24 | Other.SyncState2 | ulong |  | YES |
| 25 | Other.ContentDistributorDuration | ulong |  | YES |
| 26 | Genre.MultipleCount | ulong |  | YES |
| 27 | Genre.Name | nvarchar | 4000 | YES |
| 28 | User.LastPlayedTime | datetime |  | YES |
| 29 | User.Rating | ulong |  | YES |
| 30 | User.EffectiveRating | ulong |  | YES |
| 31 | User.ServiceRating | ulong |  | YES |
| 32 | User.Playcount.Total | ulong |  | YES |
| 33 | User.Playcount.Morning | ulong |  | YES |
| 34 | User.Playcount.Afternoon | ulong |  | YES |
| 35 | User.Playcount.Evening | ulong |  | YES |
| 36 | User.Playcount.Night | ulong |  | YES |
| 37 | User.Playcount.Weekday | ulong |  | YES |
| 38 | User.Playcount.Weekend | ulong |  | YES |
| 39 | User.Custom1 | ntext | 536870911 | YES |
| 40 | User.Custom2 | ntext | 536870911 | YES |
| 41 | User.EffectiveRatingComputed | datetime |  | YES |
| 42 | Category.MultipleCount | ulong |  | YES |
| 43 | Other.Category.Name | nvarchar | 4000 | YES |

Indexes: Genre.Name (UNIQUE: Genre.Name, Genre.MultipleCount, Other.Key); Genre.NameMultIndex (UNIQUE: Genre.MultipleCount, Genre.Name, Other.Key); Other.Bitrate (UNIQUE: Other.Bitrate, Other.Key); Other.CanonicalFileType (UNIQUE: Other.CanonicalFileType, Other.Key); Other.DatabaseDirty (UNIQUE: Other.DatabaseDirty, Other.Key); Other.FileSize (UNIQUE: Other.FileSize, Other.Key); Other.FileUrl (UNIQUE: Other.FileUrl); Other.Key (UNIQUE: Other.Key, Other.FileSize, Other.Duration); Other.MediaClassSecondaryId (UNIQUE: Other.MediaClassSecondaryId, Other.Key); Other.SyncState (UNIQUE: Other.SyncState, Other.Key); Other.SyncState2 (UNIQUE: Other.SyncState2, Other.Key); Other.Title (UNIQUE: Other.Title, Other.Key); Other.TrackingId (UNIQUE: Other.TrackingId, Other.Key); User.EffectiveRating (UNIQUE: User.EffectiveRating, Other.Key); User.EffectiveRatingComputed (UNIQUE: User.EffectiveRatingComputed, Other.Key); User.LastPlayedTime (UNIQUE: User.LastPlayedTime, Other.Key); User.Playcount.Total (UNIQUE: User.Playcount.Total, Other.Key); User.Rating (UNIQUE: User.Rating, Other.Key)

## PhotoCore (231 rows)

| # | Column | Type | Max length | Nullable |
|---|---|---|---|---|
| 1 | Photo.Key | ulong |  | NO |
| 2 | Photo.ModifiedTime | datetime |  | YES |
| 3 | Photo.Title | nvarchar | 4000 | YES |
| 4 | Photo.FileUrlExText | ntext | 536870911 | YES |
| 5 | Photo.FileUrlExBit | bit |  | YES |
| 6 | Photo.FileUrl | nvarchar | 4000 | YES |
| 7 | Photo.FileSize | ubigint |  | YES |
| 8 | Photo.Author | nvarchar | 4000 | YES |
| 9 | Photo.Comment | nvarchar | 4000 | YES |
| 10 | Photo.Height | ulong |  | YES |
| 11 | Photo.Width | ulong |  | YES |
| 12 | Photo.SyncInfo | ulong |  | YES |
| 13 | Photo.SyncState | ulong |  | YES |
| 14 | Photo.SyncState2 | ulong |  | YES |
| 15 | Photo.MediaClassPrimaryId | uniqueidentifier |  | YES |
| 16 | Photo.MediaClassSecondaryId | uniqueidentifier |  | YES |
| 17 | Photo.TrackingId | uniqueidentifier |  | YES |
| 18 | Photo.DateTimeTaken | datetime |  | YES |
| 19 | Photo.YearTaken | ulong |  | YES |
| 20 | Photo.MonthTaken | ulong |  | YES |
| 21 | Photo.DayTaken | ulong |  | YES |
| 22 | Photo.FileType | nvarchar | 4000 | YES |
| 23 | Photo.CanonicalFileType | nvarchar | 4000 | YES |
| 24 | Photo.UpdateTime | ubigint |  | YES |
| 25 | Photo.FileSyncTime | ubigint |  | YES |
| 26 | Photo.DatabaseDirty | bit |  | YES |
| 27 | Photo.FakeTitle | bit |  | YES |
| 28 | Photo.Subject | nvarchar | 4000 | YES |
| 29 | Photo.Copyright | nvarchar | 4000 | YES |
| 30 | User.Rating | ulong |  | YES |
| 31 | User.Custom1 | ntext | 536870911 | YES |
| 32 | User.Custom2 | ntext | 536870911 | YES |
| 33 | Category.MultipleCount | ulong |  | YES |
| 34 | Photo.Category.Name | nvarchar | 4000 | YES |
| 35 | Photo.DLNAProfileID | nvarchar | 4000 | YES |
| 36 | Photo.SharingStatus | ulong |  | YES |
| 37 | Photo.HasHMEACL | bit |  | YES |

Indexes: Photo.Author (UNIQUE: Photo.Author, Photo.Key); Photo.Comment (UNIQUE: Photo.Comment, Photo.Key); Photo.DatabaseDirty (UNIQUE: Photo.DatabaseDirty, Photo.Key); Photo.DateTimeTaken (UNIQUE: Photo.DateTimeTaken, Photo.Key); Photo.DayTaken (UNIQUE: Photo.DayTaken, Photo.Key); Photo.DLNAProfileID (UNIQUE: Photo.DLNAProfileID, Photo.Key); Photo.FileSize (UNIQUE: Photo.FileSize, Photo.Key); Photo.FileUrl (UNIQUE: Photo.FileUrl); Photo.HasHMEACL (UNIQUE: Photo.HasHMEACL, Photo.Key); Photo.Key (UNIQUE: Photo.Key); Photo.MediaClassSecondaryId (UNIQUE: Photo.MediaClassSecondaryId, Photo.Key); Photo.MonthTaken (UNIQUE: Photo.MonthTaken, Photo.Key); Photo.SharingStatus (UNIQUE: Photo.SharingStatus, Photo.Key); Photo.SyncState (UNIQUE: Photo.SyncState, Photo.Key); Photo.SyncState2 (UNIQUE: Photo.SyncState2, Photo.Key); Photo.Title (UNIQUE: Photo.Title, Photo.Key); Photo.TrackingId (UNIQUE: Photo.TrackingId, Photo.Key); Photo.YearTaken (UNIQUE: Photo.YearTaken, Photo.Key); User.Rating (UNIQUE: User.Rating, Photo.Key)

## PhotoExtended (231 rows)

| # | Column | Type | Max length | Nullable |
|---|---|---|---|---|
| 1 | Photo.KeyEx | ulong |  | NO |
| 2 | Photo.FileLinkTracking | image | 1073741823 | YES |
| 3 | Photo.AcquisitonTime | datetime |  | YES |
| 4 | Photo.MediaType | nvarchar | 4000 | YES |
| 5 | Photo.LinkedFileURL | nvarchar | 4000 | YES |
| 6 | CameraManufacturer.MultipleCount | ulong |  | YES |
| 7 | Photo.CameraManufacturer.Name | nvarchar | 4000 | YES |
| 8 | CameraModel.MultipleCount | ulong |  | YES |
| 9 | Photo.CameraModel.Name | nvarchar | 4000 | YES |

Indexes: Photo.KeyEx (UNIQUE: Photo.KeyEx)

## PlaylistCore (13 rows)

| # | Column | Type | Max length | Nullable |
|---|---|---|---|---|
| 1 | Playlist.Key | ulong |  | NO |
| 2 | Playlist.ModifiedTime | datetime |  | YES |
| 3 | Playlist.Title | nvarchar | 4000 | YES |
| 4 | Playlist.Author | nvarchar | 4000 | YES |
| 5 | Playlist.FileUrlExText | ntext | 536870911 | YES |
| 6 | Playlist.FileUrlExBit | bit |  | YES |
| 7 | Playlist.FileUrl | nvarchar | 4000 | YES |
| 8 | Playlist.FileLinkTracking | image | 1073741823 | YES |
| 9 | Playlist.CreationTime | datetime |  | YES |
| 10 | Playlist.MediaClassPrimaryId | uniqueidentifier |  | YES |
| 11 | Playlist.MediaClassSecondaryId | uniqueidentifier |  | YES |
| 12 | Playlist.TrackingId | uniqueidentifier |  | YES |
| 13 | Playlist.AcquisitonTime | datetime |  | YES |
| 14 | Playlist.FileType | nvarchar | 4000 | YES |
| 15 | Playlist.CanonicalFileType | nvarchar | 4000 | YES |
| 16 | Playlist.MediaType | nvarchar | 4000 | YES |
| 17 | Playlist.UpdateTime | ubigint |  | YES |
| 18 | Playlist.FileSyncTime | ubigint |  | YES |
| 19 | Playlist.DatabaseDirty | bit |  | YES |
| 20 | Playlist.FakeTitle | bit |  | YES |
| 21 | Playlist.SyncOnly | bit |  | YES |
| 22 | Playlist.Sync01 | ulong |  | YES |
| 23 | Playlist.Sync02 | ulong |  | YES |
| 24 | Playlist.Sync03 | ulong |  | YES |
| 25 | Playlist.Sync04 | ulong |  | YES |
| 26 | Playlist.Sync05 | ulong |  | YES |
| 27 | Playlist.Sync06 | ulong |  | YES |
| 28 | Playlist.Sync07 | ulong |  | YES |
| 29 | Playlist.Sync08 | ulong |  | YES |
| 30 | Playlist.Sync09 | ulong |  | YES |
| 31 | Playlist.Sync10 | ulong |  | YES |
| 32 | Playlist.Sync11 | ulong |  | YES |
| 33 | Playlist.Sync12 | ulong |  | YES |
| 34 | Playlist.Sync13 | ulong |  | YES |
| 35 | Playlist.Sync14 | ulong |  | YES |
| 36 | Playlist.Sync15 | ulong |  | YES |
| 37 | Playlist.Sync16 | ulong |  | YES |
| 38 | Playlist.MediaContentTypes | ulong |  | YES |
| 39 | Playlist.ContentDistributor | nvarchar | 4000 | YES |
| 40 | Playlist.ContentDistributorType | nvarchar | 4000 | YES |
| 41 | Playlist.IsNetworkFeed | bit |  | YES |
| 42 | Playlist.ContainsLISLContent | bit |  | YES |
| 43 | Playlist.DontCopyToDevice | bit |  | YES |
| 44 | Playlist.Count | ulong |  | YES |
| 45 | Playlist.Subtitle | nvarchar | 4000 | YES |
| 46 | Playlist.Description | nvarchar | 4000 | YES |
| 47 | Playlist.ContentDistributorListID | nvarchar | 4000 | YES |
| 48 | Playlist.SharingStatus | ulong |  | YES |
| 49 | Playlist.HasHMEACL | bit |  | YES |
| 50 | Genre.MultipleCount | ulong |  | YES |
| 51 | Genre.Name | nvarchar | 4000 | YES |
| 52 | User.LastPlayedTime | datetime |  | YES |
| 53 | User.Rating | ulong |  | YES |
| 54 | User.EffectiveRating | ulong |  | YES |
| 55 | User.ServiceRating | ulong |  | YES |
| 56 | User.Playcount.Total | ulong |  | YES |
| 57 | User.Playcount.Morning | ulong |  | YES |
| 58 | User.Playcount.Afternoon | ulong |  | YES |
| 59 | User.Playcount.Evening | ulong |  | YES |
| 60 | User.Playcount.Night | ulong |  | YES |
| 61 | User.Playcount.Weekday | ulong |  | YES |
| 62 | User.Playcount.Weekend | ulong |  | YES |
| 63 | User.Custom1 | ntext | 536870911 | YES |
| 64 | User.Custom2 | ntext | 536870911 | YES |
| 65 | User.EffectiveRatingComputed | datetime |  | YES |
| 66 | Category.MultipleCount | ulong |  | YES |
| 67 | Playlist.Category.Name | nvarchar | 4000 | YES |

Indexes: Genre.Name (UNIQUE: Genre.Name, Genre.MultipleCount, Playlist.Key); Genre.NameMultIndex (UNIQUE: Genre.MultipleCount, Genre.Name, Playlist.Key); Playlist.Author (UNIQUE: Playlist.Author, Playlist.Key); Playlist.CanonicalFileType (UNIQUE: Playlist.CanonicalFileType, Playlist.Key); Playlist.ContainsLISLContent (UNIQUE: Playlist.ContainsLISLContent, Playlist.Key); Playlist.DatabaseDirty (UNIQUE: Playlist.DatabaseDirty, Playlist.Key); Playlist.FileUrl (UNIQUE: Playlist.FileUrl); Playlist.HasHMEACL (UNIQUE: Playlist.HasHMEACL, Playlist.Key); Playlist.Key (UNIQUE: Playlist.Key); Playlist.MediaClassSecondaryId (UNIQUE: Playlist.MediaClassSecondaryId, Playlist.Key); Playlist.MediaContentTypes (UNIQUE: Playlist.MediaContentTypes, Playlist.Key); Playlist.SharingStatus (UNIQUE: Playlist.SharingStatus, Playlist.Key); Playlist.Sync01 (UNIQUE: Playlist.Sync01, Playlist.Key); Playlist.Sync02 (UNIQUE: Playlist.Sync02, Playlist.Key); Playlist.Sync03 (UNIQUE: Playlist.Sync03, Playlist.Key); Playlist.Sync04 (UNIQUE: Playlist.Sync04, Playlist.Key); Playlist.Sync05 (UNIQUE: Playlist.Sync05, Playlist.Key); Playlist.Sync06 (UNIQUE: Playlist.Sync06, Playlist.Key); Playlist.Sync07 (UNIQUE: Playlist.Sync07, Playlist.Key); Playlist.Sync08 (UNIQUE: Playlist.Sync08, Playlist.Key); Playlist.Sync09 (UNIQUE: Playlist.Sync09, Playlist.Key); Playlist.Sync10 (UNIQUE: Playlist.Sync10, Playlist.Key); Playlist.Sync11 (UNIQUE: Playlist.Sync11, Playlist.Key); Playlist.Sync12 (UNIQUE: Playlist.Sync12, Playlist.Key); Playlist.Sync13 (UNIQUE: Playlist.Sync13, Playlist.Key); Playlist.Sync14 (UNIQUE: Playlist.Sync14, Playlist.Key); Playlist.Sync15 (UNIQUE: Playlist.Sync15, Playlist.Key); Playlist.Sync16 (UNIQUE: Playlist.Sync16, Playlist.Key); Playlist.Title (UNIQUE: Playlist.Title, Playlist.Key); Playlist.TrackingId (UNIQUE: Playlist.TrackingId, Playlist.Key); User.EffectiveRating (UNIQUE: User.EffectiveRating, Playlist.Key); User.EffectiveRatingComputed (UNIQUE: User.EffectiveRatingComputed, Playlist.Key); User.LastPlayedTime (UNIQUE: User.LastPlayedTime, Playlist.Key); User.Playcount.Total (UNIQUE: User.Playcount.Total, Playlist.Key); User.Rating (UNIQUE: User.Rating, Playlist.Key)

## RadioCore (0 rows)

| # | Column | Type | Max length | Nullable |
|---|---|---|---|---|
| 1 | Track.Key | ulong |  | NO |
| 2 | Radio.ModifiedTime | datetime |  | YES |
| 3 | Radio.Title | nvarchar | 4000 | YES |
| 4 | Radio.Frequency | nvarchar | 4000 | YES |
| 5 | Radio.CallSign | nvarchar | 4000 | YES |
| 6 | Radio.LogoURL | nvarchar | 4000 | YES |
| 7 | Radio.Location | nvarchar | 4000 | YES |
| 8 | Radio.Genre | nvarchar | 4000 | YES |
| 9 | Radio.Author | nvarchar | 4000 | YES |
| 10 | Radio.ProviderName | nvarchar | 4000 | YES |
| 11 | Radio.Language | nvarchar | 4000 | YES |
| 12 | Radio.Abstract | nvarchar | 4000 | YES |
| 13 | Radio.StreamUrlExText | ntext | 536870911 | YES |
| 14 | Radio.StreamUrlExBit | bit |  | YES |
| 15 | Radio.StreamUrl | nvarchar | 4000 | YES |
| 16 | Radio.Bitrate | ulong |  | YES |
| 17 | Radio.MediaClassPrimaryId | uniqueidentifier |  | YES |
| 18 | Radio.MediaClassSecondaryId | uniqueidentifier |  | YES |
| 19 | Radio.AcquisitonTime | datetime |  | YES |
| 20 | Radio.FileType | nvarchar | 4000 | YES |
| 21 | Radio.CanonicalFileType | nvarchar | 4000 | YES |
| 22 | Radio.MediaType | nvarchar | 4000 | YES |
| 23 | Radio.TrackingId | uniqueidentifier |  | YES |

Indexes: Radio.CanonicalFileType (UNIQUE: Radio.CanonicalFileType, Track.Key); Radio.StreamUrl (IDX: Radio.StreamUrl); Radio.TrackingId (UNIQUE: Radio.TrackingId, Track.Key); Track.Key (UNIQUE: Track.Key)

## UserCore (1 rows)

| # | Column | Type | Max length | Nullable |
|---|---|---|---|---|
| 1 | User.Key | ulong |  | NO |
| 2 | User.ModifiedTime | datetime |  | YES |
| 3 | User.PerDeviceSettings | bit |  | YES |
| 4 | User.Locale | ulong |  | YES |
| 5 | MonitoredFolders.MultipleCount | ulong |  | YES |
| 6 | User.MonitoredFolders.Path | ntext | 536870911 | YES |
| 7 | Libraries.MultipleCount | ulong |  | YES |
| 8 | User.Libraries.Path | ntext | 536870911 | YES |
| 9 | ExcludedFolders.MultipleCount | ulong |  | YES |
| 10 | User.ExcludedFolders.Path | ntext | 536870911 | YES |
| 11 | ExcludedExceptionFolders.MultipleCount | ulong |  | YES |
| 12 | User.ExcludedExceptionFolders.Path | ntext | 536870911 | YES |
| 13 | User.SharingEnabled | bit |  | YES |
| 14 | User.HMEID | uniqueidentifier |  | YES |

Indexes: User.Key (UNIQUE: User.Key)

## VideoCore (9 rows)

| # | Column | Type | Max length | Nullable |
|---|---|---|---|---|
| 1 | Video.Key | ulong |  | NO |
| 2 | Video.ModifiedTime | datetime |  | YES |
| 3 | Video.PixelAspectRatioX | ulong |  | YES |
| 4 | Video.PixelAspectRatioY | ulong |  | YES |
| 5 | Video.Profile | nvarchar | 4000 | YES |
| 6 | Video.AudioBitrate | ulong |  | YES |
| 7 | Video.VideoBitrate | ulong |  | YES |
| 8 | Video.FourCC | ulong |  | YES |
| 9 | Video.SyncInfo | ulong |  | YES |
| 10 | Video.AudioFormat | uniqueidentifier |  | YES |
| 11 | Video.VideoFormat | uniqueidentifier |  | YES |
| 12 | Video.SyncState | ulong |  | YES |
| 13 | Video.SyncState2 | ulong |  | YES |
| 14 | Video.Subtitle | nvarchar | 4000 | YES |
| 15 | Video.SubtitleDescription | nvarchar | 4000 | YES |
| 16 | Video.MediaStationName | nvarchar | 4000 | YES |
| 17 | Video.MediaOriginalChannel | nvarchar | 4000 | YES |
| 18 | Video.MediaOriginalBroadcastDateTime | datetime |  | YES |
| 19 | Video.Title | nvarchar | 4000 | YES |
| 20 | Video.Duration | ulong |  | YES |
| 21 | Video.FileUrlExText | ntext | 536870911 | YES |
| 22 | Video.FileUrlExBit | bit |  | YES |
| 23 | Video.FileUrl | nvarchar | 4000 | YES |
| 24 | Video.FileSize | ubigint |  | YES |
| 25 | Video.Bitrate | ulong |  | YES |
| 26 | Video.MediaClassPrimaryId | uniqueidentifier |  | YES |
| 27 | Video.MediaClassSecondaryId | uniqueidentifier |  | YES |
| 28 | Video.DVDID | nvarchar | 4000 | YES |
| 29 | Video.TrackingId | uniqueidentifier |  | YES |
| 30 | Video.FileType | nvarchar | 4000 | YES |
| 31 | Video.CanonicalFileType | nvarchar | 4000 | YES |
| 32 | Video.UpdateTime | ubigint |  | YES |
| 33 | Video.FileSyncTime | ubigint |  | YES |
| 34 | Video.DatabaseDirty | bit |  | YES |
| 35 | Video.FakeContentDistributor | bit |  | YES |
| 36 | Video.FakeSubscriptionContentID | bit |  | YES |
| 37 | Video.FakeTitle | bit |  | YES |
| 38 | Genre.MultipleCount | ulong |  | YES |
| 39 | Genre.Name | nvarchar | 4000 | YES |
| 40 | Actor.MultipleCount | ulong |  | YES |
| 41 | Actor.Name | nvarchar | 4000 | YES |
| 42 | User.LastPlayedTime | datetime |  | YES |
| 43 | User.Rating | ulong |  | YES |
| 44 | User.EffectiveRating | ulong |  | YES |
| 45 | User.ServiceRating | ulong |  | YES |
| 46 | User.Playcount.Total | ulong |  | YES |
| 47 | User.Playcount.Morning | ulong |  | YES |
| 48 | User.Playcount.Afternoon | ulong |  | YES |
| 49 | User.Playcount.Evening | ulong |  | YES |
| 50 | User.Playcount.Night | ulong |  | YES |
| 51 | User.Playcount.Weekday | ulong |  | YES |
| 52 | User.Playcount.Weekend | ulong |  | YES |
| 53 | User.Custom1 | ntext | 536870911 | YES |
| 54 | User.Custom2 | ntext | 536870911 | YES |
| 55 | User.EffectiveRatingComputed | datetime |  | YES |
| 56 | Video.DLNAProfileID | nvarchar | 4000 | YES |
| 57 | Video.SharingStatus | ulong |  | YES |
| 58 | Video.HasHMEACL | bit |  | YES |

Indexes: Actor.Name (UNIQUE: Actor.Name, Actor.MultipleCount, Video.Key); Actor.NameMultIndex (UNIQUE: Actor.MultipleCount, Actor.Name, Video.Key); Genre.Name (UNIQUE: Genre.Name, Genre.MultipleCount, Video.Key); Genre.NameMultIndex (UNIQUE: Genre.MultipleCount, Genre.Name, Video.Key); User.EffectiveRating (UNIQUE: User.EffectiveRating, Video.Key); User.EffectiveRatingComputed (UNIQUE: User.EffectiveRatingComputed, Video.Key); User.Playcount.Total (UNIQUE: User.Playcount.Total, Video.Key); User.Rating (UNIQUE: User.Rating, Video.Key); Video.DatabaseDirty (UNIQUE: Video.DatabaseDirty, Video.Key); Video.DLNAProfileID (UNIQUE: Video.DLNAProfileID, Video.Key); Video.DVDID (UNIQUE: Video.DVDID, Video.Key); Video.FileSize (UNIQUE: Video.FileSize, Video.Key); Video.FileUrl (UNIQUE: Video.FileUrl); Video.HasHMEACL (UNIQUE: Video.HasHMEACL, Video.Key); Video.Key (UNIQUE: Video.Key, Video.FileSize, Video.Duration); Video.MediaClassSecondaryId (UNIQUE: Video.MediaClassSecondaryId, Video.Key); Video.SharingStatus (UNIQUE: Video.SharingStatus, Video.Key); Video.SyncState (UNIQUE: Video.SyncState, Video.Key); Video.SyncState2 (UNIQUE: Video.SyncState2, Video.Key); Video.Title (UNIQUE: Video.Title, Video.Key); Video.TrackingId (UNIQUE: Video.TrackingId, Video.Key)

## VideoExtended (9 rows)

| # | Column | Type | Max length | Nullable |
|---|---|---|---|---|
| 1 | Video.KeyEx | ulong |  | NO |
| 2 | Video.RecordingTime | datetime |  | YES |
| 3 | Video.ReleaseTime | datetime |  | YES |
| 4 | Video.FileLinkTracking | image | 1073741823 | YES |
| 5 | Video.Protected | bit |  | YES |
| 6 | Video.ProtectionType | nvarchar | 4000 | YES |
| 7 | Video.VideoHeight | ulong |  | YES |
| 8 | Video.VideoWidth | ulong |  | YES |
| 9 | Video.VideoFrameRate | ulong |  | YES |
| 10 | Video.EncodingTime | datetime |  | YES |
| 11 | Video.ParentalRating | nvarchar | 4000 | YES |
| 12 | Video.Copyright | nvarchar | 4000 | YES |
| 13 | Video.AcquisitonTime | datetime |  | YES |
| 14 | Video.MediaType | nvarchar | 4000 | YES |
| 15 | Video.ProviderName | nvarchar | 4000 | YES |
| 16 | Video.ProviderRating | nvarchar | 4000 | YES |
| 17 | Video.ProviderStyle | nvarchar | 4000 | YES |
| 18 | Video.ContentDistributor | nvarchar | 4000 | YES |
| 19 | Video.SubscriptionContentID | nvarchar | 4000 | YES |
| 20 | Video.DRMKeyID | nvarchar | 4000 | YES |
| 21 | Video.DRMIndividualizedVersion | nvarchar | 4000 | YES |
| 22 | Video.LinkedFileURL | nvarchar | 4000 | YES |
| 23 | Video.ShadowFileSourceFileType | nvarchar | 4000 | YES |
| 24 | Video.ShadowFileSourceDRMType | nvarchar | 4000 | YES |
| 25 | Writer.MultipleCount | ulong |  | YES |
| 26 | Video.Writer.Name | nvarchar | 4000 | YES |
| 27 | Producer.MultipleCount | ulong |  | YES |
| 28 | Video.Producer.Name | nvarchar | 4000 | YES |
| 29 | Director.MultipleCount | ulong |  | YES |
| 30 | Video.Director.Name | nvarchar | 4000 | YES |
| 31 | Publisher.MultipleCount | ulong |  | YES |
| 32 | Video.Publisher.Name | nvarchar | 4000 | YES |
| 33 | Language.MultipleCount | ulong |  | YES |
| 34 | Video.Language.Name | nvarchar | 4000 | YES |
| 35 | Category.MultipleCount | ulong |  | YES |
| 36 | Video.Category.Name | nvarchar | 4000 | YES |

Indexes: Video.KeyEx (UNIQUE: Video.KeyEx)

