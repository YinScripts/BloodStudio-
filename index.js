import 'expo'
import { services } from 'blood-native'
import { File, Paths } from 'expo-file-system'
import * as Sharing from 'expo-sharing'
import { Alert } from 'react-native'
import { makeModelSharing } from './model-sharing.cjs'

services.add('bloodstudio', makeModelSharing({ File, Paths, Sharing, Alert }))
require('blood-native/app')
