package com.fsck.k9.storage.messages

import android.content.ContentValues
import android.database.sqlite.SQLiteDatabase
import app.k9mail.legacy.mailstore.CreateFolderInfo
import com.fsck.k9.mailstore.LockableDatabase
import com.fsck.k9.mailstore.toDatabaseFolderType
import net.thunderbird.feature.account.AccountId

internal class CreateFolderOperations(
    private val lockableDatabase: LockableDatabase,
    private val accountId: AccountId,
) {
    /**
     * Creates the given folders and returns their database IDs.
     *
     * A folder whose server ID already exists is not created again; its existing ID is returned instead. Folder list
     * refreshes can run concurrently (e.g. one queued after a settings import and one started by the first mail
     * check), and each decides what to create from a snapshot taken before this write. Checking inside the write
     * transaction keeps the second refresh from adding a duplicate of every folder.
     */
    fun createFolders(folders: List<CreateFolderInfo>): Set<Long> = buildSet {
        lockableDatabase.execute(true) { db ->
            for (folder in folders) {
                val existingFolderId = db.getFolderIdByServerId(folder.serverId)
                if (existingFolderId != null) {
                    add(existingFolderId)
                    continue
                }

                val folderSettings = folder.settings
                val values = ContentValues().apply {
                    put("name", folder.name.replace("\\[(Gmail|Google Mail)]/".toRegex(), ""))
                    put("visible_limit", folderSettings.visibleLimit)
                    put("top_group", folderSettings.inTopGroup)
                    put("sync_enabled", folderSettings.isSyncEnabled)
                    put("push_enabled", folderSettings.isPushEnabled)
                    put("visible", folderSettings.isVisible)
                    put("notifications_enabled", folderSettings.isNotificationsEnabled)
                    put("server_id", folder.serverId)
                    put("local_only", false)
                    put("type", folder.type.toDatabaseFolderType())
                    put("account_id", accountId.toString())
                }

                db.insert("folders", null, values)
                    .takeIf { it != -1L }
                    ?.let(::add)
            }
        }
    }

    private fun SQLiteDatabase.getFolderIdByServerId(serverId: String): Long? {
        return query(
            "folders",
            arrayOf("id"),
            "server_id = ?",
            arrayOf(serverId),
            null,
            null,
            null,
            "1",
        ).use { cursor ->
            if (cursor.moveToFirst()) cursor.getLong(0) else null
        }
    }
}
