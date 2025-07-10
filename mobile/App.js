import React from 'react';
import { NavigationContainer } from '@react-navigation/native';
import { createStackNavigator } from '@react-navigation/stack';
import { createBottomTabNavigator } from '@react-navigation/bottom-tabs';
import { Provider } from 'react-redux';
import store from './store';

// Auth Screens
import LoginScreen from './screens/auth/LoginScreen';
import RegisterScreen from './screens/auth/RegisterScreen';

// Dashboard Screens
import DashboardScreen from './screens/dashboard/DashboardScreen';
import ProfileScreen from './screens/dashboard/ProfileScreen';

// Academic Screens
import CoursesScreen from './screens/academic/CoursesScreen';
import GradesScreen from './screens/academic/GradesScreen';
import AttendanceScreen from './screens/academic/AttendanceScreen';

// Financial Screens
import PaymentsScreen from './screens/financial/PaymentsScreen';
import TransactionsScreen from './screens/financial/TransactionsScreen';

// Library Screens
import LibraryScreen from './screens/library/LibraryScreen';
import ResourcesScreen from './screens/library/ResourcesScreen';

// Notification Screens
import NotificationsScreen from './screens/notifications/NotificationsScreen';

const Stack = createStackNavigator();
const Tab = createBottomTabNavigator();

function TabNavigator() {
  return (
    <Tab.Navigator>
      <Tab.Screen 
        name="Dashboard" 
        component={DashboardScreen}
        options={{
          tabBarIcon: ({ color, size }) => (
            <Icon name="home" color={color} size={size} />
          ),
        }}
      />
      <Tab.Screen 
        name="Courses" 
        component={CoursesScreen}
        options={{
          tabBarIcon: ({ color, size }) => (
            <Icon name="book" color={color} size={size} />
          ),
        }}
      />
      <Tab.Screen 
        name="Library" 
        component={LibraryScreen}
        options={{
          tabBarIcon: ({ color, size }) => (
            <Icon name="library" color={color} size={size} />
          ),
        }}
      />
      <Tab.Screen 
        name="Profile" 
        component={ProfileScreen}
        options={{
          tabBarIcon: ({ color, size }) => (
            <Icon name="user" color={color} size={size} />
          ),
        }}
      />
    </Tab.Navigator>
  );
}

export default function App() {
  return (
    <Provider store={store}>
      <NavigationContainer>
        <Stack.Navigator initialRouteName="Login">
          {/* Auth Stack */}
          <Stack.Screen 
            name="Login" 
            component={LoginScreen}
            options={{ headerShown: false }}
          />
          <Stack.Screen 
            name="Register" 
            component={RegisterScreen}
            options={{ headerShown: false }}
          />
          
          {/* Main App Stack */}
          <Stack.Screen 
            name="MainApp" 
            component={TabNavigator}
            options={{ headerShown: false }}
          />
          
          {/* Academic Stack */}
          <Stack.Screen name="Grades" component={GradesScreen} />
          <Stack.Screen name="Attendance" component={AttendanceScreen} />
          
          {/* Financial Stack */}
          <Stack.Screen name="Payments" component={PaymentsScreen} />
          <Stack.Screen name="Transactions" component={TransactionsScreen} />
          
          {/* Library Stack */}
          <Stack.Screen name="Resources" component={ResourcesScreen} />
          
          {/* Notifications */}
          <Stack.Screen name="Notifications" component={NotificationsScreen} />
        </Stack.Navigator>
      </NavigationContainer>
    </Provider>
  );
} 